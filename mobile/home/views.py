from django.shortcuts import *
from django.http import HttpResponse
from .models import *
from .forms import*
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import *
from django.contrib.auth.decorators import login_required
# Create your views here.
def add_phone(request):
    if request.method == 'POST':
        form = PhoneForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Thêm điện thoại thành công")
    form = PhoneForm()
    return render(request, 'add_phone.html', {'form': form})
def add_user(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Thêm người dùng thành công")
    form = CustomerForm()
    return render(request, 'add_user.html', {'form': form})
def show_phones(request):
    brands = Brand.objects.all()
    phones = Phone.objects.all()
    return render(request, 'show_phones.html', {'phones': phones, 'brands': brands})
def update_phone(request,phone_id):
    phones = Phone.objects.get(id=phone_id)
    if request.method == 'POST':
        form = PhoneForm(request.POST, instance=phones)
        if form.is_valid():
            form.save()
            return redirect('show_phones')
    else:
        form = PhoneForm(instance=phones)
    return render(request, 'update_phone.html', {'form': form})
def delete_phone(request,phone_id):
    phones = Phone.objects.get(id=phone_id)
    phones.delete()
    return redirect('show_phones')
def add_brand(request):
    if request.method == 'POST':
        form = BrandForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Thêm thương hiệu thành công")
    else:
        form = BrandForm()
    return render(request, 'add_brand.html', {'form': form})
def show_user(request):
    users = Customer.objects.all()
    return render(request, 'show_user.html', {'users': users})
def update_user(request,user_id):
    users = Customer.objects.get(id=user_id)
    if request.method == 'POST':
        if request.method == 'POST':
            form = CustomerForm(request.POST, instance=users)
            if form.is_valid():
                form.save()
                return HttpResponse("Cập nhật thành công")
    else:
        form = CustomerForm(instance=users)
    return render(request, 'update_user.html', {'form': form})
def delete_user(request,user_id):
    users = Customer.objects.get(id=user_id)
    users.delete()
    return HttpResponse("Xóa thành công")
def add_address(request):
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Thêm địa chỉ thành công")
    else:
        form = AddressForm()
    return render(request, 'add_diachi.html', {'form': form})
def website(request):
    brands = Brand.objects.all()
    phones = Phone.objects.all()
    brand = request.GET.get('brand')
    if brand:
        phones = phones.filter(name_brand__name_brand=brand)
    return render(request,'website.html',{'brands':brands,'phones':phones})
def add_version(request):
    if request.method == 'POST':
        form = VersionForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Thêm phiên bản thành công")
    else:
        form = VersionForm()
    return render(request, 'add_version.html', {'form': form})
def add_color(request):
    if request.method == 'POST':
        form = ColorForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Thêm màu sắc thành công")
    else:
        form = ColorForm()
    return render(request, 'add_color.html', {'form': form})
def in4(request,phone_id):
    brands = Brand.objects.all()
    phones = Phone.objects.get(id=phone_id)
    versions = version.objects.all()
    colors = Color.objects.all()
    return render(request,'in4.html',{'brands':brands,'phone':phones, 'versions': versions, 'colors': colors})
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) 
    else:
        form = RegisterForm()
    return render(request, 'dky.html', {'form': form})
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user) 
            return redirect('website')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})
def logout_view(request):
    logout(request)
    return redirect('website')
@login_required(login_url='login')
def order_view(request, phone_id):
    if request.method== "POST": 
        phone = Phone.objects.get(id=phone_id)
        version_id = request.POST.get("version")
        color_id = request.POST.get("color")
        quantity = int(request.POST.get("quantity", 1))
        selected_version = version.objects.get(id=version_id)
        selected_color = Color.objects.get(id=color_id)
        return render(request, "order_summary.html", { "phone": phone,"version": selected_version,"color": selected_color, "quantity": quantity
    })
def checkout_page(request):
    if request.method == "POST":
        phone = Phone.objects.get(id=request.POST.get("phone_id"))
        selected_version = version.objects.get(id=request.POST.get("version_id"))
        selected_color = Color.objects.get(id=request.POST.get("color_id"))
        quantity = int(request.POST.get("quantity", 1))
        address = request.POST.get("address")
        Order.objects.create(user=request.user,name=phone,version=selected_version,color=selected_color,quantity=quantity,address=address
        )
        return render(request, "checkout_page.html", {
            "phone": phone,
            "version": selected_version,
            "color": selected_color,
            "quantity": quantity,
            "address": address
        })
@login_required(login_url='login')
def show_history(request):
    history = Order.objects.filter(user=request.user)
    return render(request, 'history.html', {'history': history})

