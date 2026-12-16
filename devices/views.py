from pydoc import cli

from django.shortcuts import render, redirect
from .models import Device,DeviceHistory
from ping3 import ping
import psutil
import speedtest

from django.core.mail import send_mail
from django.conf import settings
from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
from django.utils import timezone

from django.contrib.auth.decorators import login_required, user_passes_test

def is_admin(user):
    return user.groups.filter(name="Admin").exists()

def is_engineer(user):
    return user.groups.filter(name="Network Engineer").exists()

def is_viewer(user):
    return user.groups.filter(name="Viewer").exists()

def is_admin_or_engineer(user):
    return (
        user.groups.filter(name="Admin").exists() or
        user.groups.filter(name="Network Engineer").exists()
    )
@login_required()
def device_list(request):
    devices = Device.objects.all()
    search = request.GET.get('search', '')

    if search:
        devices = Device.objects.filter(device_name__icontains=search) | \
                  Device.objects.filter(ip_address__icontains=search)

    device_data = []

    from django.utils import timezone

    for device in devices:
        response = ping(device.ip_address, timeout=1)

        if response:
            status = "🟢 Online"
            latency = round(response * 1000, 2)

            # Update last seen and uptime
            device.last_seen = timezone.now()
            device.uptime_percent = 100


            if device.email_sent:
                device.email_sent = False

            device.save()

            DeviceHistory.objects.create(
                device=device,
                status="Online",
                latency=f"{latency} ms"
            )

        else:
            status = "🔴 Offline"
            latency = "N/A"

            device.last_offline = timezone.now()
            device.uptime_percent = 0
            device.save()

            DeviceHistory.objects.create(
                device=device,
                status="Offline",
                latency="N/A"
            )


            if not device.email_sent:
                send_mail(
                    "🚨 Network Alert",
                    f"{device.device_name} ({device.ip_address}) is OFFLINE.",
                    settings.EMAIL_HOST_USER,
                    ["patelraj06230@gmail.com"],
                    fail_silently=False,
                )

                device.email_sent = True
                device.save()

        try:
            send_mail(
                subject="🚨 Network Health Alert",
                message=f"""
        Device Name : {device.device_name}
        IP Address  : {device.ip_address}
        Status      : Offline

        Please check the device immediately.
        """,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=True,
            )
        except Exception:
            pass

        device_data.append({
            "device": device,
            "status": status,
            "latency": latency
        })

    total_devices = len(device_data)
    online_devices = sum(1 for d in device_data if "Online" in d["status"])
    offline_devices = total_devices - online_devices

     #System Monitoring
    cpu_usage = psutil.cpu_percent(interval=1)
    ram_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage('/').percent

    # Internet Speed Test
    try:
        st = speedtest.Speedtest()
        st.get_best_server()

        download_speed = round(st.download() / 1_000_000, 2)  # Mbps
        upload_speed = round(st.upload() / 1_000_000, 2)  # Mbps

    except Exception:
        download_speed = 0
        upload_speed = 0

    router_count = Device.objects.filter(device_type="Router").count()
    switch_count = Device.objects.filter(device_type="Switch").count()
    server_count = Device.objects.filter(device_type="Server").count()
    firewall_count = Device.objects.filter(device_type="Firewall").count()


    return render(request, "devices/device_list.html", {
        "device_data": device_data,
        "total_devices": total_devices,
        "online_devices": online_devices,
        "offline_devices": offline_devices,

        "router_count": router_count,
        "switch_count": switch_count,
        "server_count": server_count,
        "firewall_count": firewall_count,

        "cpu_usage": cpu_usage,
        "ram_usage": ram_usage,
        "disk_usage": disk_usage,

        "download_speed": download_speed,
        "upload_speed": upload_speed,

    })

@login_required
@user_passes_test(is_admin_or_engineer)
def add_device(request):
    if request.method == "POST":
        Device.objects.create(
            device_name=request.POST["device_name"],
            ip_address=request.POST["ip_address"],
            device_type=request.POST["device_type"],
            vendor=request.POST["vendor"],
            location=request.POST["location"],
        )
        return redirect("device_list")

    return render(request, "devices/add_device.html")


@login_required()
def download_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="network_report.pdf"'

    doc = SimpleDocTemplate(response)

    data = [["Device", "IP Address", "Type", "Vendor", "Location"]]

    devices = Device.objects.all()

    for device in devices:
        data.append([
            device.device_name,
            device.ip_address,
            device.device_type,
            device.vendor,
            device.location,
        ])

    table = Table(data)

    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR', (0,0), (-1,0), colors.whitesmoke),
        ('GRID', (0,0), (-1,-1), 1, colors.black),
        ('BACKGROUND', (0,1), (-1,-1), colors.beige),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('BOTTOMPADDING', (0,0), (-1,0), 10),
    ]))

    doc.build([table])

    return response

@login_required()
@user_passes_test(is_admin_or_engineer)
def edit_device(request, id):
    device = Device.objects.get(id=id)

    if request.method == "POST":
        device.device_name = request.POST["device_name"]
        device.ip_address = request.POST["ip_address"]
        device.device_type = request.POST["device_type"]
        device.vendor = request.POST["vendor"]
        device.location = request.POST["location"]
        device.save()

        return redirect("device_list")

    return render(request, "devices/edit_device.html", {"device": device})

@login_required()
@user_passes_test(is_admin)
def delete_device(request, id):
    device = Device.objects.get(id=id)
    device.delete()
    return redirect("device_list")

@login_required()
def history(request):
    history = DeviceHistory.objects.select_related('device').order_by('-event_time')
    return render(request, "devices/history.html", {
        "history": history
    })

from ping3 import ping

@login_required()
def topology(request):
    devices = Device.objects.all()

    for device in devices:
        response = ping(device.ip_address, timeout=1)

        if response:
            device.status = "Online"
        else:
            device.status = "Offline"

    return render(request, "devices/topology.html", {
        "devices": devices
    })