from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import IronMan, Review, Certificate
from .forms import ReviewForm, CertificateForm, IronManFilterForm


# Home view - Display all heroes with filter
def home(request):
    # Get all heroes - objects.all()
    heros = IronMan.objects.all()
    
    # Filter form
    form = IronManFilterForm(request.GET)
    
    # Apply filters using objects.filter()
    if form.is_valid():
        name = form.cleaned_data.get('name')
        gender = form.cleaned_data.get('gender')
        min_age = form.cleaned_data.get('min_age')
        max_age = form.cleaned_data.get('max_age')
        hobby = form.cleaned_data.get('hobby')
        
        # Filter by name
        if name:
            heros = heros.filter(name__icontains=name)
        
        # Filter by gender
        if gender:
            heros = heros.filter(gender=gender)
        
        # Filter by age range
        if min_age:
            heros = heros.filter(age__gte=min_age)
        if max_age:
            heros = heros.filter(age__lte=max_age)
        
        # Filter by hobby
        if hobby:
            heros = heros.filter(hobby__icontains=hobby)
    
    context = {
        'heros': heros,
        'form': form,
    }
    return render(request, 'iron_index.html', context)


# Hero detail view
def contact_hero(request, hero_id):
    hero = get_object_or_404(IronMan, id=hero_id)
    
    # Get reviews for this hero - objects.filter()
    reviews = Review.objects.filter(ironman=hero, is_approved=True)
    
    # Get certificates for this hero
    certificates = Certificate.objects.filter(ironman=hero, is_verified=True)
    
    context = {
        'hero': hero,
        'reviews': reviews,
        'certificates': certificates,
    }
    return render(request, 'ironman/contact_hero.html', context)


# Add review for a hero
def add_review(request, hero_id):
    hero = get_object_or_404(IronMan, id=hero_id)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        
        # Check if form data is valid - is_valid()
        if form.is_valid():
            review = form.save(commit=False)
            review.ironman = hero
            review.save()
            messages.success(request, 'Review submitted successfully! Awaiting approval.')
            return redirect('contact_hero', hero_id=hero_id)
        else:
            # Form has errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = ReviewForm(initial={'ironman': hero})
    
    context = {
        'form': form,
        'hero': hero,
    }
    return render(request, 'ironman/add_review.html', context)


# Add certificate for a hero
def add_certificate(request, hero_id):
    hero = get_object_or_404(IronMan, id=hero_id)
    
    if request.method == 'POST':
        form = CertificateForm(request.POST)
        
        # Check if form data is valid
        if form.is_valid():
            certificate = form.save(commit=False)
            certificate.ironman = hero
            certificate.save()
            messages.success(request, 'Certificate added successfully!')
            return redirect('contact_hero', hero_id=hero_id)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CertificateForm(initial={'ironman': hero})
    
    context = {
        'form': form,
        'hero': hero,
    }
    return render(request, 'ironman/add_certificate.html', context)


# View all reviews - with filtering
def view_reviews(request):
    # Get all approved reviews - objects.filter()
    reviews = Review.objects.filter(is_approved=True).select_related('ironman')
    
    # Filter by hero if specified
    hero_id = request.GET.get('hero_id')
    if hero_id:
        reviews = reviews.filter(ironman_id=hero_id)
    
    # Filter by minimum rating
    min_rating = request.GET.get('min_rating')
    if min_rating:
        reviews = reviews.filter(rating__gte=min_rating)
    
    context = {
        'reviews': reviews,
        'heroes': IronMan.objects.all(),
    }
    return render(request, 'ironman/view_reviews.html', context)


# View all certificates - with filtering
def view_certificates(request):
    # Get all verified certificates
    certificates = Certificate.objects.filter(is_verified=True).select_related('ironman')
    
    # Filter by certificate type
    cert_type = request.GET.get('type')
    if cert_type:
        certificates = certificates.filter(certificate_type=cert_type)
    
    # Filter by hero
    hero_id = request.GET.get('hero_id')
    if hero_id:
        certificates = certificates.filter(ironman_id=hero_id)
    
    context = {
        'certificates': certificates,
        'heroes': IronMan.objects.all(),
    }
    return render(request, 'ironman/view_certificates.html', context)

    