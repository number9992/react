from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
# Create your models here.

class CreateUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email','first_name','last_name','password1','password2']


class Category(models.Model):
    sub_category = models.ForeignKey('self',on_delete=models.CASCADE,related_name='sub_categories',null=True,blank=True)
    #  mối quan hệ đệ quy (foreignkey self : cho phép thừa kế lại chính nó cho phép dnah mục này danh mục con của danh mục đó
    #  điện tử là danh mục cho và điện thoại là danh mục con
    # related_name ='sub_categories' cho phép truy cập danh mục con bằng cách goij danh muc cha
    # is_sub: xem đâ có phải danh mục con hay k
    # slug : để tạo url view

    is_sub = models.BooleanField(default=False)
    #  xem dday cos phari lowps con k
    name = models.CharField(max_length=120,null=True,blank=True)
    slug = models.SlugField(max_length=120, unique=True)
    #  slug url daaxn view
    def __str__(self):
        return self.name

class Product(models.Model):
    category = models.ManyToManyField(Category,related_name='product')
    # Ví dụ: Sản phẩm "iPhone 15" có thể thuộc cả "Điện thoại" và "Hàng mới về".
    name = models.CharField(max_length=200,null=True)
    price = models.FloatField(default=0)
    digital =models.BooleanField(default=False,null=False,blank=False)
    image = models.ImageField(null=True,blank=True)
    views = models.IntegerField(default=0)
    describe =models.TextField(null=True,blank=True)
    def __str__(self):
        return self.name
    # method truy cập và chỉnh hàm đó như 1 biến  dùng để tùy chỉnh các dữ liệu đã đc khai báo
    @property
    def ImageURl(self):
        #  xử lý ngoại lệ
        try:
            url =self.image.url
        except:
            url= ''
        #     nếu k có file ảnh thì sẽ để là rỗng tránh lỗi ở trang web
        return url



class Order(models.Model):
    customer = models.ForeignKey(User,on_delete=models.SET_NULL,blank=True,null=True)
    date_order= models.DateTimeField(auto_now_add=True)
    complete = models.BooleanField(default=False,null=True,blank=False)
    transaction_id = models.CharField(max_length=200,null=True)
    def __str__(self):
        return str(self.id)

    @property
    #  có property khi gọi biến k cần vd get_cart_items()
    # coi def như 1 biên
    def get_cart_items(self):
        orderitems =self.orderitem_set.all()
        # lấy ra tất cả các sản phẩm của giỏi hàng
        total = sum([item.quantity for item in orderitems])
        #  tổng sẽ bằng số lượng sản phẩm của từng item sẽ công vào với nhau
        return total
    @property
    def get_cart_total(self):
        orderitems = self.orderitem_set.all()
        total = sum([item.get_total for  item in orderitems])
        #  toongr  từng hàm tính tổng của từng orderitem )
        return total

class OrderItem(models.Model):
    product = models.ForeignKey(Product,on_delete=models.SET_NULL,blank=True,null=True)
    order = models.ForeignKey(Order,on_delete=models.SET_NULL,blank=True,null=True)
    quantity = models.IntegerField(default=0,null=True,blank=True)
    data_added = models.DateTimeField(auto_now_add=True)

    @property
    def get_total(self):
        total = self.product.price * self.quantity
        #  tổng bằng giá của sản phầm * tổng số sản phẩm
        return total





class ShippingAddress(models.Model):
    customer = models.ForeignKey(User,on_delete=models.SET_NULL,blank=True,null=True)
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, blank=True, null=True)
    address = models.CharField(max_length=200,null=True)
    city = models.CharField(max_length=200,null=True)
    state= models.CharField(max_length=200,null=True)
    mobile = models.CharField(max_length=200,null=True)
    date_added = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.address


