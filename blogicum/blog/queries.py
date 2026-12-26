from django.core.paginator import Paginator
from django.db.models import Count
from django.utils import timezone

from .models import Post

PAGE_SIZE = 10


def publication_list(queryset=None, only_published=True):
    if queryset is None:
        queryset = Post.objects.all()
    if only_published:
        queryset = queryset.filter(
            category__is_published=True,
            is_published=True,
            pub_date__lte=timezone.now(),
        )
    return (
        queryset.select_related('author', 'category', 'location')
        .annotate(comment_count=Count('responses'))
        .order_by(*Post._meta.ordering)
    )


def page_for(request, queryset):
    paginator = Paginator(queryset, PAGE_SIZE)
    return paginator.get_page(request.GET.get('page'))
