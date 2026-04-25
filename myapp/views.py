# Admin: View all products
def admin_view_products(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'Admin/admin_view_products.html', {'products': products})

# Admin: View all orders (purchase requests)
def admin_view_orders(request):
    orders = PurchaseRequest.objects.all().order_by('-created_at')
    return render(request, 'Admin/admin_view_orders.html', {'orders': orders})




from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth import authenticate, login
# Create your views here.
def index(request):
    return render(request,'index.html')



def seller_register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        image = request.FILES.get('image')
        proof = request.FILES.get('proof')

        # Create Custom User
        user = CustomUSer.objects.create_user(
            username=username,
            password=password,
            is_active=False   # 🔥 NEW SELLERS ARE INACTIVE BY DEFAULT

        )
        user.usertype = "seller"
        user.viewpass = password
        user.save()

        # Create Seller Profile
        Seller.objects.create(
            user=user,
            name=name,
            phone=phone,
            email=email,
            address=address,
            image=image,
            proof=proof
        )

        return redirect('/')   #

    return render(request, 'seller_reg.html')





def user_reg(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        image = request.FILES.get('image')

        # Create login account
        user = CustomUSer.objects.create_user(
            username=username,
            password=password
        )
        user.usertype = "customer"
        user.viewpass = password
        user.save()

        Customer.objects.create(
            user=user,
            name=name,
            phone=phone,
            email=email,
            address=address,
            image=image
        )

        return redirect('login_view')

    return render(request, 'user_reg.html')



def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # Store user id in session
            request.session['uid'] = user.id

            # Check usertype
            if user.is_superuser:
                messages.success(request, "Admin logged in successfully!")
                return redirect('/admin_home')

            elif user.usertype == "seller":
                messages.success(request, "Seller logged in successfully!")
                return redirect('/seller_home')

            elif user.usertype == "customer":
                messages.success(request, "Customer logged in successfully!")
                return redirect('/user_home')

            else:
                messages.error(request, "Invalid user type.")
                return redirect('/login')

        else:
            messages.error(request, "Invalid username or password.")
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')





def admin_home(request):
    return render(request,'Admin/admin_home.html')


from django.shortcuts import render
from .models import Customer, Seller

# View all Users
def admin_view_users(request):
    users = Customer.objects.all()
    return render(request, 'Admin/admin_view_users.html', {'users': users})


# View all Sellers
def admin_view_sellers(request):
    sellers = Seller.objects.all()
    return render(request, 'Admin/admin_views_sellers.html', {'sellers': sellers})



from django.shortcuts import redirect, get_object_or_404

from django.contrib import messages

def toggle_seller_status(request, user_id):
    user = get_object_or_404(CustomUSer, id=user_id)

    # Toggle status
    user.is_active = not user.is_active
    user.save()

    if user.is_active:
        messages.success(request, "✅ Seller Activated")
    else:
        messages.error(request, "❌ Seller Deactivated")

    return redirect('admin_view_sellers')


#########SELLER#####
def seller_home(request):
    return render(request,'Seller/seller_home.html')

##################################################333333
# import pickle
# import pandas as pd
# from django.http import JsonResponse

# model = pickle.load(open("mobile_price_model.pkl", "rb"))
# import pickle
# import pandas as pd
# from django.shortcuts import render, redirect
# from django.http import JsonResponse
# from .models import Seller

# model = pickle.load(open("mobile_price_model.pkl", "rb"))


# def predict_price(request):
#     if request.method != "POST":
#         return JsonResponse({"error": "Only POST allowed"}, status=400)

#     try:
      
#         brand = request.POST.get("brand")
#         ram_gb = int(request.POST.get("ram_gb"))
#         storage_gb = int(request.POST.get("storage_gb"))
#         battery_health = int(request.POST.get("battery_health"))
#         age_years = int(request.POST.get("age_years"))
#         original_price = int(request.POST.get("original_price"))
#         condition = request.POST.get("condition")

        
#         input_dict = {
#             "ram_gb": ram_gb,
#             "storage_gb": storage_gb,
#             "battery_health": battery_health,
#             "age_years": age_years,
#             "original_price": original_price,
#         }

       
#         input_dict[f"brand_{brand}"] = 1
#         input_dict[f"condition_{condition}"] = 1

     
#         input_df = pd.DataFrame([input_dict])

       
#         for col in model.feature_names_in_:
#             if col not in input_df.columns:
#                 input_df[col] = 0

       
#         input_df = input_df[model.feature_names_in_]

      
#         predicted_price = model.predict(input_df)[0]

       
#         if predicted_price < 0:
#             predicted_price = abs(predicted_price)

#         return JsonResponse({"price": round(predicted_price, 2)})

#     except Exception as e:
#         return JsonResponse({"error": str(e)}, status=500)


from django.http import JsonResponse
import pandas as pd
import pickle

model = pickle.load(open("mobile_price_model.pkl", "rb"))

def predict_price(request):
    if request.method != "POST":
        return JsonResponse({"error": "Only POST allowed"}, status=400)

    try:
        brand = request.POST.get("brand")
        ram_gb = int(request.POST.get("ram_gb"))
        storage_gb = int(request.POST.get("storage_gb"))
        battery_health = int(request.POST.get("battery_health"))
        age_years = int(request.POST.get("age_years"))
        original_price = int(request.POST.get("original_price"))
        condition = request.POST.get("condition")

        # Prepare input
        input_dict = {
            "ram_gb": ram_gb,
            "storage_gb": storage_gb,
            "battery_health": battery_health,
            "age_years": age_years,
            "original_price": original_price,
        }

        input_dict[f"brand_{brand}"] = 1
        input_dict[f"condition_{condition}"] = 1

        input_df = pd.DataFrame([input_dict])

        # Match model columns
        for col in model.feature_names_in_:
            if col not in input_df.columns:
                input_df[col] = 0

        input_df = input_df[model.feature_names_in_]

        # Prediction
        predicted_price = model.predict(input_df)[0]

        # Fix negative
        if predicted_price < 0:
            predicted_price = abs(predicted_price)

        # 🔥 FIX: cap price
        predicted_price = min(predicted_price, original_price * 0.9)

        return JsonResponse({"price": round(predicted_price, 2)})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Seller, Product
import pandas as pd
from django.contrib import messages
from django.shortcuts import render, redirect
import pandas as pd

def add_product(request):
    seller = Seller.objects.get(user=request.user)

    if request.method == "POST":
        try:
            # Form values
            brand = request.POST.get("brand")
            model_name = request.POST.get("model_name")
            ram_gb = int(request.POST.get("ram_gb"))
            storage_gb = int(request.POST.get("storage_gb"))
            battery_health = int(request.POST.get("battery_health"))
            age_years = int(request.POST.get("age_years"))
            original_price = int(request.POST.get("original_price"))
            condition = request.POST.get("condition")
            image = request.FILES.get("image")

            # ML Input
            input_dict = {
                "ram_gb": ram_gb,
                "storage_gb": storage_gb,
                "battery_health": battery_health,
                "age_years": age_years,
                "original_price": original_price,
            }

            input_dict[f"brand_{brand}"] = 1
            input_dict[f"condition_{condition}"] = 1

            input_df = pd.DataFrame([input_dict])

            # Match model features
            for col in model.feature_names_in_:
                if col not in input_df.columns:
                    input_df[col] = 0

            input_df = input_df[model.feature_names_in_]

            # Prediction
            predicted_price = model.predict(input_df)[0]

            # Fix negative
            if predicted_price < 0:
                predicted_price = abs(predicted_price)

            # 🔥 IMPORTANT FIX
            predicted_price = min(predicted_price, original_price * 0.9)

            # Save product
            Product.objects.create(
                seller=seller,
                brand=brand,
                model_name=model_name,
                ram_gb=ram_gb,
                storage_gb=storage_gb,
                battery_health=battery_health,
                age_years=age_years,
                original_price=original_price,
                condition=condition,
                predicted_price=round(predicted_price, 2),
                image=image
            )

            messages.success(request, "✅ Product added successfully!")

            return redirect("seller_home")

        except Exception as e:
            return JsonResponse({"error": str(e)})

    return render(request, "Seller/add_product.html")



# def add_product(request):
#     seller = Seller.objects.get(user=request.user)

#     if request.method == "POST":
#         try:
#             # Get form values
#             brand = request.POST.get("brand")
#             model_name = request.POST.get("model_name")
#             ram_gb = int(request.POST.get("ram_gb"))
#             storage_gb = int(request.POST.get("storage_gb"))
#             battery_health = int(request.POST.get("battery_health"))
#             age_years = int(request.POST.get("age_years"))
#             original_price = int(request.POST.get("original_price"))
#             condition = request.POST.get("condition")
#             # description = request.POST.get("description")
#             image = request.FILES.get("image")

#             # 🔥 Recalculate price in backend (Never trust frontend)
#             input_dict = {
#                 "ram_gb": ram_gb,
#                 "storage_gb": storage_gb,
#                 "battery_health": battery_health,
#                 "age_years": age_years,
#                 "original_price": original_price,
#             }

#             input_dict[f"brand_{brand}"] = 1
#             input_dict[f"condition_{condition}"] = 1

#             input_df = pd.DataFrame([input_dict])

#             for col in model.feature_names_in_:
#                 if col not in input_df.columns:
#                     input_df[col] = 0

#             input_df = input_df[model.feature_names_in_]

#             predicted_price = model.predict(input_df)[0]

#             if predicted_price < 0:
#                 predicted_price = abs(predicted_price)

#             # Save product
#             Product.objects.create(
#                 seller=seller,
#                 brand=brand,
#                 model_name=model_name,
#                 ram_gb=ram_gb,
#                 storage_gb=storage_gb,
#                 battery_health=battery_health,
#                 age_years=age_years,
#                 original_price=original_price,
#                 condition=condition,
#                 predicted_price=round(predicted_price, 2),
#                 image=image
#             )
            
#             messages.success(request, "Product added successfully!")

#             return redirect("seller_home")

#         except Exception as e:
#             return JsonResponse({"error": str(e)})

#     return render(request, "Seller/add_product.html")

from django.shortcuts import render
from .models import Product, Seller

def seller_products(request):
    seller = Seller.objects.get(user=request.user)
    products = Product.objects.filter(seller=seller).order_by('-created_at')

    return render(request, "Seller/seller_products.html", {
        "products": products
    })

def seller_orders(request):
    seller=Seller.objects.get(user=request.user)
    products = PurchaseRequest.objects.filter(seller=seller)
    

    return render(request,'Seller/seller_orders.html',{'pro':products})

def mark_as_delivered(request, order_id):
    try:
        order = PurchaseRequest.objects.get(id=order_id, seller__user=request.user)
        order.delivery_status = 'delivered'
        order.save()
        from django.contrib import messages
        messages.success(request, "Order marked as delivered!")
    except PurchaseRequest.DoesNotExist:
        from django.contrib import messages
        messages.error(request, "Order not found or unauthorized.")
    return redirect('seller_orders')

def delete_product(request, product_id):
    try:
        seller = Seller.objects.get(user=request.user)
        product = Product.objects.get(id=product_id, seller=seller)
        product.delete()
        from django.contrib import messages
        messages.success(request, "Product deleted successfully!")
    except Product.DoesNotExist:
        from django.contrib import messages
        messages.error(request, "Product not found or unauthorized.")
    return redirect('seller_products')

##################USER###############333
def user_home(request):
    return render(request,'User/user_home.html')

def user_view_products(request):
    products = Product.objects.all().order_by('-created_at')
    
    # Get all unique brands for filter dropdown
    brands = Product.objects.values_list('brand', flat=True).distinct()
    
    # Get all unique conditions for filter dropdown
    conditions = Product.objects.values_list('condition', flat=True).distinct()
    
    # Search and filter logic
    search_brand = request.GET.get('brand', '')
    search_condition = request.GET.get('condition', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    
    if search_brand:
        products = products.filter(brand__icontains=search_brand)
    
    if search_condition:
        products = products.filter(condition__icontains=search_condition)
    
    if min_price:
        try:
            products = products.filter(predicted_price__gte=float(min_price))
        except ValueError:
            pass
    
    if max_price:
        try:
            products = products.filter(predicted_price__lte=float(max_price))
        except ValueError:
            pass

    return render(request, "User/user_view_products.html", {
        "products": products,
        "brands": brands,
        "conditions": conditions,
        "selected_brand": search_brand,
        "selected_condition": search_condition,
        "min_price": min_price,
        "max_price": max_price
    })


def product_detail(request, product_id):
    try:
        product = Product.objects.get(id=product_id)
        seller = product.seller
        purchase_request = None
        
        # Check if user is authenticated and is a customer
        if request.user.is_authenticated and request.user.usertype == "customer":
            try:
                customer = Customer.objects.get(user=request.user)
                purchase_request = PurchaseRequest.objects.filter(
                    customer=customer,
                    product=product
                ).first()
            except Customer.DoesNotExist:
                pass
        
        return render(request, "User/product_detail.html", {
            "product": product,
            "seller": seller,
            "purchase_request": purchase_request
        })
    except Product.DoesNotExist:
        return render(request, "User/product_detail.html", {
            "error": "Product not found"
        })




from django.shortcuts import render, get_object_or_404, redirect
from .models import PurchaseRequest, Customer
from django.contrib.auth.decorators import login_required

@login_required
def customer_approved_requests(request):
    try:
        customer = Customer.objects.get(user=request.user)

        approved_requests = PurchaseRequest.objects.filter(
            customer=customer,
            status='accepted'
        ).select_related('product', 'seller')

        context = {
            'approved_requests': approved_requests
        }
        return render(request, 'User/approved_requests.html', context)

    except Customer.DoesNotExist:
        return render(request, 'User/approved_requests.html', {'error': 'Customer profile not found'})

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import PurchaseRequest

def payment_page(request, request_id):
    purchase_request = get_object_or_404(
        PurchaseRequest,
        id=request_id,
        customer__user=request.user,
        status='accepted'
    )

    # 🔥 WHEN USER CLICKS SUBMIT (PAYMENT)
    if request.method == "POST":
        # Mark as paid
        purchase_request.payment_status = 'paid'
        purchase_request.save()

        messages.success(request, "Payment Completed Successfully ✅")

        # Redirect back to purchase requests page
        return redirect('view_purchase_requests')

    context = {
        'request_obj': purchase_request,
        'product': purchase_request.product
    }
    return render(request, 'User/payment_page.html', context)

##################WISHLIST####################
def add_to_wishlist(request, product_id):
    if request.user.is_authenticated and request.user.usertype == "customer":
        try:
            customer = Customer.objects.get(user=request.user)
            product = Product.objects.get(id=product_id)
            
            # Add to wishlist (will ignore if already exists due to unique_together)
            wishlist_item, created = Wishlist.objects.get_or_create(
                customer=customer,
                product=product
            )
            
            if created:
                return JsonResponse({"status": "success", "message": "Added to wishlist", "added": True})
            else:
                return JsonResponse({"status": "info", "message": "Already in wishlist", "added": False})
                
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)
    else:
        return JsonResponse({"status": "error", "message": "Please login to add to wishlist"}, status=401)


def remove_from_wishlist(request, product_id):
    if request.user.is_authenticated and request.user.usertype == "customer":
        try:
            customer = Customer.objects.get(user=request.user)
            product = Product.objects.get(id=product_id)
            
            wishlist_item = Wishlist.objects.filter(
                customer=customer,
                product=product
            ).delete()
            
            return JsonResponse({"status": "success", "message": "Removed from wishlist"})
                
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)
    else:
        return JsonResponse({"status": "error", "message": "Please login"}, status=401)


def is_in_wishlist(request, product_id):
    if request.user.is_authenticated and request.user.usertype == "customer":
        try:
            customer = Customer.objects.get(user=request.user)
            product = Product.objects.get(id=product_id)
            
            exists = Wishlist.objects.filter(
                customer=customer,
                product=product
            ).exists()
            
            return JsonResponse({"in_wishlist": exists})
                
        except Exception as e:
            return JsonResponse({"in_wishlist": False})
    else:
        return JsonResponse({"in_wishlist": False})


def view_wishlist(request):
    if request.user.is_authenticated and request.user.usertype == "customer":
        try:
            customer = Customer.objects.get(user=request.user)
            wishlist_items = Wishlist.objects.filter(customer=customer).order_by('-added_at')
            products = [item.product for item in wishlist_items]
            
            return render(request, "User/wishlist.html", {
                "products": products,
                "wishlist_items": wishlist_items
            })
        except Customer.DoesNotExist:
            return render(request, "User/wishlist.html", {
                "error": "Customer profile not found"
            })
    else:
        return redirect('login_view')




##################PURCHASE REQUEST####################
def send_purchase_request(request, product_id):
    if request.user.is_authenticated and request.user.usertype == "customer":
        try:
            customer = Customer.objects.get(user=request.user)
            product = Product.objects.get(id=product_id)
            seller = product.seller
            
            if request.method == "POST":
                message = request.POST.get('message', '')
                
                # Create or update purchase request
                purchase_request, created = PurchaseRequest.objects.get_or_create(
                    customer=customer,
                    product=product,
                    defaults={
                        'seller': seller,
                        'message': message,
                        'status': 'requested'
                    }
                )
                
                # If already exists, update message and status
                if not created:
                    purchase_request.message = message
                    purchase_request.status = 'requested'
                    purchase_request.save()
                    return JsonResponse({"status": "info", "message": "Request updated"})
                
                return JsonResponse({"status": "success", "message": "Purchase request sent successfully!"})
            
            # Check if request already exists
            existing_request = PurchaseRequest.objects.filter(
                customer=customer,
                product=product
            ).first()
            
            return render(request, "User/purchase_request.html", {
                "product": product,
                "seller": seller,
                "existing_request": existing_request
            })
            
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)
    else:
        return JsonResponse({"status": "error", "message": "Please login first"}, status=401)


def view_purchase_requests(request):
    if request.user.is_authenticated and request.user.usertype == "customer":
        try:
            customer = Customer.objects.get(user=request.user)
            purchase_requests = PurchaseRequest.objects.filter(customer=customer).order_by('-created_at')
            delivered_requests = purchase_requests.filter(delivery_status='delivered')
            
            return render(request, "User/my_purchase_requests.html", {
                "purchase_requests": purchase_requests,
                "delivered_requests": delivered_requests
            })
        except Customer.DoesNotExist:
            return render(request, "User/my_purchase_requests.html", {
                "error": "Customer profile not found"
            })
    else:
        return redirect('login_view')


def seller_purchase_requests(request):
    if request.user.is_authenticated and request.user.usertype == "seller":
        try:
            seller = Seller.objects.get(user=request.user)
            purchase_requests = PurchaseRequest.objects.filter(seller=seller).order_by('-created_at')
            
            # Count by status
            pending_count = purchase_requests.filter(status='pending').count()
            accepted_count = purchase_requests.filter(status='accepted').count()
            rejected_count = purchase_requests.filter(status='rejected').count()
            
            return render(request, "Seller/purchase_requests.html", {
                "purchase_requests": purchase_requests,
                "pending_count": pending_count,
                "accepted_count": accepted_count,
                "rejected_count": rejected_count
            })
        except Seller.DoesNotExist:
            return render(request, "Seller/purchase_requests.html", {
                "error": "Seller profile not found"
            })
    else:
        return redirect('login_view')


def update_purchase_request(request, request_id):
    if request.user.is_authenticated and request.user.usertype == "seller":
        try:
            purchase_request = PurchaseRequest.objects.get(id=request_id)
            
            # Verify seller owns this request
            if purchase_request.seller.user != request.user:
                from django.contrib import messages
                messages.error(request, "Unauthorized action")
                return redirect('seller_purchase_requests')
            
            if request.method == "POST":
                new_status = request.POST.get('status')
                
                if new_status in ['accepted', 'rejected']:
                    purchase_request.status = new_status
                    purchase_request.save()
                    from django.contrib import messages
                    status_text = 'Accepted' if new_status == 'accepted' else 'Rejected'
                    messages.success(request, f"Purchase request {status_text}!")
                    return redirect('seller_purchase_requests')
                
                from django.contrib import messages
                messages.error(request, "Invalid status")
                return redirect('seller_purchase_requests')
            
        except PurchaseRequest.DoesNotExist:
            from django.contrib import messages
            messages.error(request, "Request not found")
            return redirect('seller_purchase_requests')
        except Exception as e:
            from django.contrib import messages
            messages.error(request, str(e))
            return redirect('seller_purchase_requests')
    else:
        return redirect('login_view')


def cancel_purchase_request(request, request_id):
    if request.user.is_authenticated and request.user.usertype == "customer":
        try:
            purchase_request = PurchaseRequest.objects.get(id=request_id)
            customer = Customer.objects.get(user=request.user)
            
            # Verify customer owns this request
            if purchase_request.customer != customer:
                from django.contrib import messages
                messages.error(request, "Unauthorized action")
                return redirect('view_purchase_requests')
            
            purchase_request.status = 'cancelled'
            purchase_request.save()
            
            from django.contrib import messages
            messages.success(request, "Purchase request cancelled successfully!")
            return redirect('view_purchase_requests')
            
        except PurchaseRequest.DoesNotExist:
            from django.contrib import messages
            messages.error(request, "Request not found")
            return redirect('view_purchase_requests')
        except Exception as e:
            from django.contrib import messages
            messages.error(request, str(e))
            return redirect('view_purchase_requests')
    else:
        return redirect('login_view')





@login_required
def customer_chat(request, product_id):
    customer = Customer.objects.get(user=request.user)
    product = Product.objects.get(id=product_id)
    seller = product.seller

    # 🔥 THIS LINE FIXES EVERYTHING
    room, created = ChatRoom.objects.get_or_create(
        customer=customer,
        seller=seller,
        product=product
    )

    messages = Message.objects.filter(room=room).order_by('timestamp')

    return render(request, "User/customer_chat.html", {
        "room": room,
        "messages": messages,
        "seller": seller   # ✅ YOU MISSED THIS ALSO
    })
    
from django.shortcuts import get_object_or_404

@login_required
def seller_chat(request, product_id, customer_id):

    # ✅ Seller (correct)
    seller = Seller.objects.get(user=request.user)

    # ✅ Get Customer using USER ID (IMPORTANT FIX)
    customer = get_object_or_404(Customer, user__id=customer_id)

    # ✅ Room
    room, created = ChatRoom.objects.get_or_create(
        product_id=product_id,
        seller=seller,
        customer=customer
    )

    messages = Message.objects.filter(room=room)

    return render(request, 'Seller/seller_chat.html', {
        'room': room,
        'messages': messages,
        'customer': customer
    })


from django.shortcuts import redirect

@login_required
def send_message(request, room_id):
    if request.method == "POST":
        room = ChatRoom.objects.get(id=room_id)

        Message.objects.create(
            room=room,
            sender=request.user,
            message=request.POST.get("message")
        )

    # ✅ redirect back to same chat page
    return redirect(request.META.get('HTTP_REFERER'))



@login_required
def seller_chat_list(request):
    seller = Seller.objects.get(user=request.user)

    rooms = ChatRoom.objects.filter(seller=seller).order_by('-created_at')

    return render(request, "Seller/seller_chat_list.html", {
        "rooms": rooms
    })


    