from django.shortcuts import render, redirect
from finance.models import Expense, Income, Sponsor
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout as auth_logout
from django.db.models import Sum
from django.contrib.auth.decorators import login_required

# Register Page


def register(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password == confirm_password:

            User.objects.create_user(
                username=username,
                password=password
            )

            return render(request, 'show_credentials.html', {
                'username': username,
                'password': password
            })

    return render(request, 'register.html')

    # Show Credentials


def show_credentials(request):
    return render(request, 'show_credentials.html')

# Login Page


def login_page(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')

        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')

# home page


@login_required
def home(request):
    username = request.user.username
    return render(request, 'home.html', {'username': username})

# Dashboard


@login_required
def dashboard(request):

    expenses = Expense.objects.filter(user=request.user)
    incomes = Income.objects.filter(user=request.user)

    total = expenses.aggregate(total=Sum('amount'))['total'] or 0
    total_income = incomes.aggregate(total=Sum('amount'))['total'] or 0

    total_budget = total_income - total
    warning = None

    if total > total_income:
        warning = "Warning! Your expense have exceed your budget"
    return render(request, 'dashboard.html', {
        'expenses': expenses,
        'incomes': incomes,
        'total': total,
        'total_income': total_income,
        'total_budget': total_budget,
        'warning': warning
    })

    # Add Income


@login_required
def add_income(request):

    if request.method == "POST":

        source = request.POST.get('source')
        amount = request.POST.get('amount')
        date = request.POST.get('date')

        Income.objects.create(
            user=request.user,
            source=source,
            amount=amount,
            date=date
        )

        return redirect('dashboard')

    return render(request, 'add_income.html')

    # Add Expense


@login_required
def add_expense(request):

    if request.method == "POST":

        crop_name = request.POST.get('crop_name')
        category = request.POST.get('category')
        amount = request.POST.get('amount')
        date = request.POST.get('date')
        notes = request.POST.get('notes')

        Expense.objects.create(
            user=request.user,
            crop_name=crop_name,
            category=category,
            amount=amount,
            date=date,
            notes=notes
        )

        return redirect('dashboard')

    return render(request, 'add_expense.html')

    # Update Income


@login_required
def update_income(request, id):

    income = Income.objects.get(id=id, user=request.user)

    if request.method == "POST":
        income.source = request.POST.get('source')
        income.amount = request.POST.get('amount')
        income.date = request.POST.get('date')

        income.save()
        return redirect('dashboard')

    return render(request, 'update_income.html', {'income': income})

    # Update Expense


@login_required
def update_expense(request, id):

    expense = Expense.objects.get(id=id, user=request.user)

    if request.method == "POST":
        expense.crop_name = request.POST.get('crop_name')
        expense.category = request.POST.get('category')
        expense.amount = request.POST.get('amount')
        expense.date = request.POST.get('date')
        expense.notes = request.POST.get('notes')

        expense.save()
        return redirect('dashboard')

    return render(request, 'update_expense.html', {'expense': expense})
    # Delete Expense


@login_required
def delete_expense(request, id):
    expense = Expense.objects.get(id=id)
    expense.delete()
    return redirect('/dashboard/')

# Delete Income


@login_required
def delete_income(request, id):
    income = Income.objects.get(id=id)
    income.delete()
    return redirect('/dashboard/')

# Report Page


@login_required
def reports(request):

    total = Expense.objects.filter(user=request.user).aggregate(
        Sum('amount'))['amount__sum'] or 0
    total_income = Income.objects.filter(user=request.user).aggregate(
        Sum('amount'))['amount__sum'] or 0

    total_budget = total_income - total

    monthly_expense = Expense.objects.filter(user=request.user) .values('date__month') \
        .annotate(total=Sum('amount'))

    monthly_income = Income.objects.filter(user=request.user) .values('date__month') \
        .annotate(total=Sum('amount'))

    return render(request, 'reports.html', {
        'expenses': total,
        'incomes': total_income,
        'total': total,
        'total_income': total_income,
        'total_budget': total_budget,
        'monthly_expense': monthly_expense,
        'monthly_income': monthly_income,


    })


# logout


def logout(request):
    auth_logout(request)
    return redirect('home')

# sponsor


@login_required
def sponsor(request):
    sponsor = Sponsor.objects.all()
    return render(request, "sponsors.html", {'sponsor': sponsor})
