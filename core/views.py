from django.contrib import messages
from django.db.models import Count
from django.http import Http404
from django.shortcuts import render, redirect
from django.core.paginator import Paginator

from .form import SearchForm
from .models import Media, Review


def index(request):
    if request.method == 'POST':
        # Get the data
        data = request.POST.dict()

        # Create the query params
        query_params = 'page=1&' + '&'.join([f'{key}={value}' for key, value in data.items() if value and key != 'csrfmiddlewaretoken'])

        # Redirect with query parameters
        return redirect(f"?{query_params}")

    # Handling the GET request

    data = request.GET.dict()  # Get the data from the query parameters
    form = SearchForm(initial=data)

    query_params = '&'.join([f'{key}={value}' for key, value in data.items() if value and key != 'page'])

    # initializing the queryset
    queryset = Media.objects.annotate(review_count=Count('reviews'))

    # Parse the data
    media_type = data.get('type')
    name = data.get('name')
    director = data.get('director')
    year_start = data.get('year_start')
    year_end = data.get('year_end')
    rate_start = data.get('rate_start')
    rate_end = data.get('rate_end')
    order_by = data.get('order_by')

    # Apply filters
    if media_type:
        queryset = queryset.filter(type=media_type)
    if name:
        queryset = queryset.filter(title__icontains=name)
    if director:
        queryset = queryset.filter(director__name__icontains=director)
    if year_start:
        queryset = queryset.filter(release_year__gte=year_start)
    if year_end:
        queryset = queryset.filter(release_year__lte=year_end)
    if rate_start:
        queryset = queryset.filter(IMDb__gte=rate_start)
    if rate_end:
        queryset = queryset.filter(IMDb__lte=rate_end)
    if order_by:
        queryset = queryset.order_by(order_by)

    # Create the paginator
    items_per_page = 4
    page_number = request.GET.get('page', 1)
    media_paginator = Paginator(queryset, items_per_page)
    total_pages = media_paginator.num_pages

    # Get the media list for the current page
    try:
        media_list = media_paginator.page(page_number)
    except:
        media_list = []

    context = {
        'media_list': media_list,
        'has_previous': int(page_number) > 1,
        'has_next': int(page_number) < total_pages,
        'current_page': page_number,
        'total_pages': total_pages,
        'form': form,
        'query_params': query_params,
    }

    return render(request, 'index.html', context)


def media_detail(request, media_slug):
    try:
        media = Media.objects.filter(slug=media_slug).first()
        reviews = media.reviews.all()

    except AttributeError:
        raise Http404("Resource not found")

    if request.method == 'POST' and request.user.is_authenticated:

        review_content = request.POST.get('content')

        # Check if the user has already submitted a review for this media
        existing_review = Review.objects.filter(media=media, user=request.user).first()

        if existing_review:
            messages.error(request, "You have already reviewed this media.")
        else:
            if review_content.strip():  # Ensure the review is not empty
                # Create a new review
                Review.objects.create(
                    media=media,
                    user=request.user,
                    review_content=review_content,
                )
                return redirect('media_detail', media_slug=media_slug)
            else:
                messages.error(request, "Review content cannot be empty.")

    elif request.method == 'POST' and not request.user.is_authenticated:
        messages.error(request, "You have to first login...")

    return render(request, 'media_detail.html', {
        'media': media,
        'reviews': reviews,
    })
