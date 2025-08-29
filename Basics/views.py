from django.shortcuts import render

# Create your views here.
def Add(request):
    if request.method=='POST':
        num1=int(request.POST.get('txt_number1'))
        num2=int(request.POST.get('txt_number2'))
        sum=num1+num2
        return render(request,'Basics/Add.html',{'result':sum,'num1':num1,'num2':num2})
    else:
        return render(request,'Basics/Add.html')

def Calc(request):
    if request.method=='POST':
        n1=int(request.POST.get('firstnum'))
        n2=int(request.POST.get('secnumber'))
        btn=request.POST.get('submit')
        if btn=='+':
            res=n1+n2
        elif btn=='-':
            res=n1-n2
        elif btn=='*':
            res=n1*n2
        else:
            res=n1/n2        
        return render(request,'Basics/calculator.html',{'result':res})
    else:
        return render(request,'Basics/calculator.html')
 


