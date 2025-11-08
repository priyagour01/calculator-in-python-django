from django.shortcuts import render

# Create your views here.

def home(request):
    result = ""
    if request.method == "POST":
        num1 = request.POST.get('num1')
        num2 = request.POST.get('num2')
        operation = request.POST.get('operation')

        try:
            n1 = float(num1)
            n2 = float(num2)
            if operation == "add":
                result = n1 + n2
            elif operation == "sub":
                result = n1 - n2
            elif operation == "mul":
                result = n1 * n2
            elif operation == "div":
                if n2 != 0:
                    result = n1 / n2
                else:
                    result = "Cannot divide by zero!"
        except:
            result = "Invalid input!"
    
    return render(request, 'home.html', {'result': result})
