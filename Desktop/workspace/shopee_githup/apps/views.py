import json
from itertools import product

from django.contrib.auth import authenticate, login ,logout as auth_logout ,decorators

from django.shortcuts import render ,redirect
from pip._internal.commands import completion
import json

from django.contrib import messages

from .models import *
from django.http import HttpResponse ,JsonResponse
from django.contrib.auth.forms import UserCreationForm
from django.views import View
from django.contrib.auth.models import User
# Create your views here.


class Register(View):

    def get(self,request):
        form = CreateUserForm()
        products = Product.objects.all()
        categories = Category.objects.filter(is_sub=False)
        return render(request,'apps/register.html',{'form':form,'products':products,'categories':categories})
    def post(self,request):
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')


        return render(request,'apps/register.html',{'form':form})





def Login(request):
    if request.user.is_authenticated:
        return redirect('home')
    #      chuyển hướng người sang url khác
    if request.method =="POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request ,username=username,password=password)

        if user is not None:
            login(request,user)
            return  redirect('home')
        else:
            messages.info(request,'tài khoản mật khẩu không đúng')
    products = Product.objects.all()
    categories = Category.objects.filter(is_sub=False)
    context = {'products':products,'categories':categories,'products':products,'categories':categories}
    return render(request,'apps/login.html',context)

def seached(request):
    if request.method =="POST":
        if request.user.is_authenticated:
            customer = request.user
            order, create = Order.objects.get_or_create(customer=customer, complete=False)
            items = order.orderitem_set.all()
            cartItem = order.get_cart_items
            user_login = 'show'
            user_not_login ='hidden'

        else:
            items = []
            order = {'get_cart_items': 0, 'get_cart_total': 0}
            cartItem = 0
            user_login = 'show'
            user_not_login = 'hidden'
        products = Product.objects.all()
        categories = Category.objects.filter(is_sub=False)


        seached = request.POST.get('seach')
        keys = Product.objects.filter(name__contains=seached)
    #      filter : lọc , name__contains các tên chứa cái người dùng post lêbn

    return render(request,'apps/search.html',{'seached':seached, 'keys':keys,'products': products, 'cartItem': cartItem,'categories':categories,'user_login':user_login,'user_not_login':user_not_login})
def logout(request):
    auth_logout(request)
    return redirect('login')

def home(request):
    if request.user.is_authenticated:
        customer = request.user
        order, create = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
        cartItem = order. get_cart_items
        user_login = "show"
        user_not_login = "hidden"

    else:
        items = []
        order = {'get_cart_items': 0, 'get_cart_total': 0}
        cartItem = 0
        user_login = "hidden"
        user_not_login= "show"
    products = Product.objects.all()
    categories = Category.objects.filter(is_sub=False)

    context={'products':products,'cartItem':cartItem,"user_login":user_login,"user_not_login":user_not_login,'categories':categories}
    return render(request,'apps/home.html',context)

def category(request):
    categories = Category.objects.filter(is_sub =False)
    active_category = request.GET.get('category','')
    if active_category:
        products =Product.objects.filter(category__slug=active_category)
    #      lấy sản phẩm nào có đuôi url đến view trunngf với người dùng post lên
    if request.user.is_authenticated:
        customer = request.user
        order, create = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
        cartItem = order.get_cart_items
        user_login = "show"
        user_not_login = "hidden"

    else:
        items = []
        order = {'get_cart_items': 0, 'get_cart_total': 0}
        cartItem = 0
        user_login = "hidden"
        user_not_login = "show"


    context={'products':products,'active_category':active_category,'categories':categories,'items':items,'cartItem':cartItem,'user_login':user_login,'user_not_login':user_not_login}

    return render(request,'apps/category.html',context)


@decorators.login_required(login_url='login')
def cart (request):
    if request.user.is_authenticated:
        #  kiểm tra người dùng
        customer = request.user
        #  đang có user muống truy cập vào customer _---> customer = request.user.customer
        #  gắn đối tượng đã đăng nhập truy ngược vào model customer để lấy dữ liệu đó
        order, created = Order.objects.get_or_create(customer=customer,complete =False)
        # lấy tất cả các các giỏ hàng của khách hàng đang đăng nhập và cho nó chưa hoàn thành  nếu chưa có khách hàng này và đã hoàn thành thì sẽ k created
        items = order.orderitem_set.all()
        cartItem = order. get_cart_items
        user_login ="show"
        user_not_login ="hidden"
    #     đang có order muốn truy nhập vào orderitem thì   items = order.orderitem_set.all()
    #    lấy toàn bộ mặt hàng trong giỏ hàng
    #
    #
    else :
        items =[]
        order={'get_cart_items':0,'get_cart_total':0}
        cartItem =['get_cart_items']
        user_login ="hidden"
        user_not_login ="show"
    #      nếu k đăng nhập thì giỏ hàng k có gì
    categories = Category.objects.filter(is_sub=False)
    context ={'items':items,'order':order,'cartItem':cartItem ,'user_login':user_login,'user_not_login':user_not_login,'categories':categories}
    return render(request,'apps/cart.html',context)
@decorators.login_required(login_url='login')
def checkout (request):
    if request.user:
        customer = request.user
        order, create = Order.objects.get_or_create(customer=customer, complete=False)
        items = order.orderitem_set.all()
        cartItem = order. get_cart_items
        user_login ="show"
        user_not_login ="hidden"


    else :
        items = []
        order = {'get_cart_items': 0, 'get_cart_total': 0}
        cartItem =['get_cart_items']
        user_login ="hidden"
        user_not_login ="show"
    categories = Category.objects.filter(is_sub=False)

    context ={'items':items,'order':order,'cartItem':cartItem,'user_login':user_login,'user_not_login':user_not_login,'categories':categories}
    return render(request,'apps/checkout.html',context)

def detail(request):
    if request.user.is_authenticated:
        customer = request.user
        order ,created = Order.objects.get_or_create(customer=customer, complete =False)
        items = order.orderitem_set.all()
        cartItem = order.get_cart_items
        user_login = "show"
        user_not_login = "hidden"
        bts_buy = "show"
    else :
        items = []
        order = {'get_cart_items': 0, 'get_cart_total': 0}
        cartItem =0
        user_login ="hidden"
        user_not_login ="show"
        bts_buy ="hidden"
    id = request.GET.get('product_id')

    c = Product.objects.get(id=id)
    c.views += 1
    c.save()


    categories = Category.objects.filter(is_sub=False)

    products = Product.objects.filter(id=id)
    context ={'items':items,'order':order,'cartItem':cartItem,'user_login':user_login,'user_not_login':user_not_login,'categories':categories,'products':products,'id':id,'bts_buy':bts_buy}
    return render(request,'apps/details.html',context)


# def updateItem(request):
#     data = json.loads(request.body)
#     productId =data['productId']
#     action = data['action']
#     customer = request.user.customer
#     product = Product.objects.get(id = productId)
#     order, created = Order.objects.get_or_create(customer=customer, complete=False)
#     orderItem, created = OrderItem.objects.get_or_create(order=order, product=product)
#     if action == 'add':
#         orderItem.quantity += 1
#     elif action == 'remove':
#         orderItem.quantity -= 1
#
#     orderItem.save()
#
#     if orderItem.quantity <= 0:
#         orderItem.delete()
#
#     return  JsonResponse('added',safe=False)
import json
from django.http import JsonResponse
from .models import Product, Order, OrderItem
from django.views.decorators.csrf import csrf_exempt
# as
# @csrf_exempt  # ⚠️ Chỉ dùng tạm để test nếu bạn chưa xử lý CSRF đúng cách
def updateItem(request):
    print("Method:", request.method)
    print("Raw body:", request.body)
    #  in ra phương thức bên js gửi là gì trên terminal
    #  in ra json bên js gửi
    if request.method != 'POST':
        return JsonResponse({'error': 'Invalid method'}, status=405)

    data = json.loads(request.body)
    #  gán biến bên js gửi sang là json chuyển sang dạng dictionary  bằng cách
    #  json.loads(request.body : chuyển từ json sang dictionary
    print("Parsed data:", data)
    #  in ra dạng đã chuyển đổi

    productId = data.get('productId')
    #  lấy id sp đã đc gửi
    action = data.get('action')
    #  lấy hành động

    if not productId or not action:
        return JsonResponse({'error': 'Missing productId or action'}, status=400)
    #  nếu k có 1 trong 2 gửi vể sẽ báo nỗi
    customer = request.user
    #  lấy thông tin người dùng hiện tại
    product = Product.objects.get(id=productId)
    #  lấy sp theo yêu cầu của json gửi productId
    order, created = Order.objects.get_or_create(customer=customer, complete=False)
    #  tìm đơn hàng của khách hàng nếu k có thì tạo thêm
    orderItem, created = OrderItem.objects.get_or_create(order=order, product=product)
    #  tìm từng item một nếu k có thì tạo thêm
    if action == 'add':
        orderItem.quantity += 1
    #      là phương thhwucs json gửi là add thì số lượng sản phẩm công 1
    elif action == 'remove':
        orderItem.quantity -= 1
    elif action == 'delete':
        orderItem.quantity = 0
    orderItem.save()
    # lưu thay đổi

    if orderItem.quantity <= 0:
        orderItem.delete()
    #     nếu là 0 xóa khỏi giỏ hàng

    return  JsonResponse('added',safe=False)
#  trả về dưới dạng json bên consle

def updateItem_Detail(request):
    if request.method == 'POST':
        customer = request.user
        quantity = request.POST.get('quantity')
        id=request.POST.get('productId')
        product = Product.objects.get(id=id)


        order, created = Order.objects.get_or_create(customer=customer, complete=False)
        #  tìm đơn hàng của khách hàng nếu k có thì tạo thêm
        orderItem, created = OrderItem.objects.get_or_create(order=order, product=product)

        orderItem.quantity += int(quantity)
        orderItem.save()
        if request.user:
            customer = request.user
            order, create = Order.objects.get_or_create(customer=customer, complete=False)
            items = order.orderitem_set.all()
            cartItem = order.get_cart_items
            user_login = "show"
            user_not_login = "hidden"


        else:
            items = []
            order = {'get_cart_items': 0, 'get_cart_total': 0}
            cartItem = ['get_cart_items']
            user_login = "hidden"
            user_not_login = "show"
        categories = Category.objects.filter(is_sub=False)

        context = {'items': items, 'order': order, 'cartItem': cartItem, 'user_login': user_login,
                   'user_not_login': user_not_login, 'categories': categories}
        return render(request, 'apps/checkout.html', context)


