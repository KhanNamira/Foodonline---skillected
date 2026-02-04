from django.shortcuts import render,redirect
from .forms import UserForm, VendorForm
from django.contrib import messages
from .models import User

# Create your views here.

def registerUser(request):
    if request.method == "POST":
        form = UserForm(request.POST)
        if form.is_valid():
            # --CREATE THE USER USING THE FORM
            # password = form.cleaned_data['password']
            # user = form.save(commit=False)
            # user.set_password(password)
            # user.role = User.CUSTOMER
            # user.save()

            # --CREATE USER USING CREATE_USER METHOD
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = User.objects.create_user(first_name = first_name, last_name = last_name, username = username, email = email, password = password)
            user.role = User.CUSTOMER
            user.save()
            messages.error(request, 'Your account has been registered successfully!')
            return redirect(registerUser)
        else:
            print("invalid form")
            print(form.errors)
    else:
        form= UserForm()
    context = {
        'form': form
    }
    return render(request, 'accounts/registerUser.html', context)


def registerVendor(request):
    if request.method == 'POST':
        user_form = UserForm(request.POST)
        vendor_form = VendorForm(request.POST)

        if user_form.is_valid() and vendor_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.role = User.RESTAURANT
            user.is_active = True
            user.save()

            vendor = vendor_form.save(commit=False)
            vendor.user = user
            vendor.is_approved = False   # wait for admin approval
            vendor.save()

            messages.success(request, 'Restaurant registered successfully! Please wait for approval.')
            return redirect('registerVendor')
        else:
            print(user_form.errors, vendor_form.errors)

    else:
        user_form = UserForm()
        vendor_form = VendorForm()

    context = {
        'user_form': user_form,
        'vendor_form': vendor_form
    }
    return render(request, 'accounts/registerVendor.html', context)
