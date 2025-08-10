from django.shortcuts import render, get_object_or_404
from category . models import Category
from.models import Product

# Create your views here.

def store(request , category_slug = None):
    categories = None
    products   = None

    if category_slug != None:
        categories    = get_object_or_404(Category, slug = category_slug )
                       # كدا هيجيب كاتيجوري واحد
        products      = Product.objects.filter(category= categories , is_available = True )
                        #تصنيف المنتجات بالكاتيجوري
                        #  +
                        #  get_object_or_404  في عملية تمت قبل كدا وهي 
                        
        product_count = products.count()

    else:
        products      = Product.objects.all().filter(is_available = True)
                          # عشان بداية الامر
                          # عاوزين نجيب كله
        product_count = products.count()
        
    context       = {'products': products,
                    'product_count': product_count }

    return render (request,'store/store.html' , context)

# Product.objects.all().filter() Vs    Product.objects.filter()
# عشان بداية الامر             Vs     + تصنيف المنتجات بالكاتيجوري 
# عاوزين نجيب كله             VS      get_object_or_404  في عملية تمت قبل كدا وهي
# عملية بدائية                VS

def product_detail(request, category_slug, product_slug):
    try:
        single_product = Product.objects.get(category__slug =category_slug , slug = product_slug )
    except Exception as e: 
        raise e
    context = {'single_product':single_product }

    return render (request , 'store/product_detail.html' , context)
    #  single_product access to all Product Model fields
    # بدون لووب (for) لأإنه وإحد




# يُعد استخدام except Exception كـ e في كتلة try-except
#  طريقة شاملة لالتقاط ومعالجة الأخطاء
#  أو الاستثناءات غير المتوقعة التي قد تحدث أثناء تنفيذ كتلة التعليمات البرمجية.

#  In Django, as in general Python programming, the use of except Exception as e in a try-except block serves as a comprehensive way to catch and handle unexpected errors or exceptions that might occur during the execution of a code block.
# Here's why this construct is valuable:
# Catching Broad Exceptions:
# Exception is the base class for most built-in, non-system-exiting exceptions in Python. By catching Exception, you ensure that your code can handle a wide range of potential errors without needing to specify every single exception type individually.
# Accessing Exception Details:
# The as e part assigns the caught exception object to a variable, typically e. This allows you to access attributes and methods of the exception object, such as e.args (for arguments passed to the exception) or e.__class__.__name__ (for the exception's class name). This information is crucial for:
# Logging: You can log detailed error messages, including the type of exception and its specifics, which aids in debugging and understanding the root cause of issues in your Django application.
# Custom Error Handling: Based on the exception's type or content, you can implement specific error handling logic, such as returning a custom error page or message to the user, or performing cleanup actions.
# Preventing Application Crashes:
# By catching exceptions, you prevent unhandled errors from crashing your Django application, leading to a more robust and user-friendly experience. Instead of a server error, you can present a graceful error message or redirect the user.
# While except Exception as e is powerful for general error handling, it's often recommended to catch more specific exception types when possible, as this allows for more precise error handling and avoids masking critical system-level exceptions like SystemExit or KeyboardInterrupt. However, for general-purpose error catching and logging in Django views or utilities, except Exception as e is a common and effective pattern.