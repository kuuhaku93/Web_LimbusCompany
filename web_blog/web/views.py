from django.shortcuts import render,redirect,HttpResponse
from django.views import View
from .models import User,Blog
from .forms import AddBlog

class TestFailed(View):
    def get(self, request):
        return render(request, "web/hack.html")

class Login(View):
    def get(self, request):
        return render(request, "web/login.html")

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        query = f"SELECT * FROM web_user WHERE UserName = '{username}' AND PassWord='{password}'"
        #u=User.objects.raw(query)
        results = list(User.objects.raw(query))
        if results:
        #if(u is not None):
            request.session['userID'] = User.objects.get(UserName=username).id
            return redirect("index/?auth=1")
        else:
            return render(request,"web/login.html", {'error': 'Sai tài khoản hoặc mật khẩu'})
            


class Index(View):
    def get(self,request):
        auth_flag = request.GET.get('auth')
        if auth_flag == '1':
            b=Blog.objects.select_related('CreaterID').filter(Status=True)
            context={"Blogs":b}
            return render(request,"web/blog.html",context)
        else:
            return redirect('login')

class Profile(View):
    def get(self,request):
        u=User.objects.get(id=request.session['userID'])
        context={"User":u}
        return render(request,"web/profile.html",context)  

class NewBlog(View):
    def get(self,request):
        form = AddBlog
        return render(request,"web/newBlog.html",{"f":form})

    def post(self,request):
        form = AddBlog(request.POST)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.CreaterID = User.objects.get(id=request.session['userID'])
            blog.save()
            return redirect("../index/?auth=1")
        else:
            print(form.errors)
            return HttpResponse('ĐĂNG BÀI THẤT BẠI')
    
# class DanhSach(View):
#     def get(seft,request):
#         h = Hotel.objects.filter(Status=True)
#         context={"hotel":h}
#         return render(request,"web/danhsach.html",context)
    
# class SapXep(View):
#     def get(seft,request):
#         h = Hotel.objects.filter(Status=True)
#         context={"hotel":h}
#         return render(request,"web/sapxep.html",context)

# class SapXepTheoTen(View):
#     def get(seft,request):
#         h = Hotel.objects.filter(Status=True).order_by('HotelName')
#         context={"hotel":h}
#         return render(request,"web/sapxep.html",context)

# class SapXepTheoRating(View):
#     def get(seft,request):
#         h = Hotel.objects.filter(Status=True).order_by('-Rating')
#         context={"hotel":h}
#         return render(request,"web/sapxep.html",context)
    
# class ViTri(View):
#     def get(seft,request):
#         v=Hotel.objects.values('Location').filter(Status=True).distinct()
#         h = Hotel.objects.filter(Status=True)
#         context={"hotel":h,"vitri":v,"vitridachon":"Tất cả"}
#         return render(request,"web/vitri.html",context)
    
#     def post(seft,request):
#         vc=request.POST.get('city')
#         v=Hotel.objects.values('Location').filter(Status=True).distinct()
#         if request.POST.get('city')=="Tất cả":
#             return redirect('vitri')
#         h = Hotel.objects.filter(Location=request.POST.get('city'),Status=True)
#         context={"hotel":h,"vitri":v,"vitridachon":vc}
#         return render(request,"web/vitri.html",context)


# class PhongTrong(View):
#     def get(seft,request):
#         h = Hotel.objects.filter(RoomAvilable__gt=0,Status=True)
#         context={"hotel":h}
#         return render(request,"web/phongtrong.html",context)

# class DatPhong(View):
#     def get(seft,request):
#         h = Hotel.objects.filter(Status=True)
#         u = User.objects.filter(Status=True)
#         context={"hotel":h,"user":u}
#         return render(request,"web/datphong.html",context)
    
# class NewHotel(View):
#     def get(self,request):
#         a=AddHotel
#         return render(request,"web/newhotel.html",{"f":a})

#     def post(self,request):
#         newhotel=AddHotel(request.POST)
#         if newhotel.is_valid():
#             newhotel.save()
#             return redirect('danhsach')
#         else:
#             return HttpResponse('THÊM KHÁCH SẠN THẤT BẠI')

# class DeleteHotel(View):
#     def get(seft,request,hotel_id):
#         h = Hotel.objects.get(pk=hotel_id)
#         #h.Status=False
#         h.save()
#         return redirect('danhsach')
    
# class NewUser(View):
#     def get(self,request):
#         a=AddUser
#         return render(request,"web/newuser.html",{"f":a})

#     def post(self,request):
#         newuser=AddUser(request.POST)
#         if newuser.is_valid():
#             h=Hotel.objects.get(HotelName=(newuser.cleaned_data["BookingRoom"]).HotelName)
#             h.RoomAvilable-=1
#             h.save()
#             newuser.save()
#             return redirect('datphong')
#         else:
#             return HttpResponse('ĐẶT PHÒNG THẤT BẠI')

# class DeleteUser(View):
#     def get(seft,request,user_id):
#         u = User.objects.get(pk=user_id)
#         u.Status=False
#         h=Hotel.objects.get(HotelName=u.BookingRoom)
#         h.RoomAvilable+=1
#         h.save()
#         u.save()
#         return redirect('datphong')