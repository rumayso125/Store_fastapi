from  .views import UserProfileAdmin, CategoryAdmin, ProductAdmin, SubCategoryAdmin,ProductImageAdmin, ReviewAdmin
from fastapi import FastAPI
from sqladmin import  Admin
from shop_app.database.db  import engine

def setup_admin(myproject:FastAPI):
    admin = Admin(myproject, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(SubCategoryAdmin)
    admin.add_view(CategoryAdmin)
    admin.add_view(ReviewAdmin)
    admin.add_view(ProductAdmin)
    admin.add_view(ProductImageAdmin)
