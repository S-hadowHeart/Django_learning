# Django ORM Queries & Filtering - Complete Guide

## objects.all() - Get All Records

```python
from .models import IronMan

# Get all heroes
all_heroes = IronMan.objects.all()

# Count all
count = IronMan.objects.all().count()

# Check if exists
exists = IronMan.objects.all().exists()

# Iterate
for hero in IronMan.objects.all():
    print(hero.name)
```

---

## objects.filter() - Filter Records

**Concept**: Get records that match condition

### Basic Filter
```python
# Get all male heroes
male_heroes = IronMan.objects.filter(gender='M')

# Get heroes age 30 or more
adults = IronMan.objects.filter(age__gte=30)

# Multiple conditions (AND)
result = IronMan.objects.filter(gender='M', age__gte=30)
```

### Filter with Lookups
```python
# Exact match
IronMan.objects.filter(name='Tony Stark')

# Case-insensitive contains
IronMan.objects.filter(name__icontains='iron')

# Greater than
IronMan.objects.filter(age__gt=25)

# Less than or equal
IronMan.objects.filter(age__lte=60)

# Starts with
IronMan.objects.filter(name__startswith='T')

# In list
IronMan.objects.filter(gender__in=['M', 'F'])

# Range
IronMan.objects.filter(age__range=[20, 40])
```

### Chaining Filters
```python
# Filter then filter again
heroes = IronMan.objects.filter(gender='M').filter(age__gte=25)

# Equivalent to
heroes = IronMan.objects.filter(gender='M', age__gte=25)
```

---

## objects.exclude() - Opposite of filter()

```python
# Get all except male
non_male = IronMan.objects.exclude(gender='M')

# Get all except old
young = IronMan.objects.exclude(age__gte=60)

# Combine
result = IronMan.objects.filter(age__gte=18).exclude(gender='F')
```

---

## objects.get() - Get Single Record

```python
# Get by ID
hero = IronMan.objects.get(id=1)

# Get by name
hero = IronMan.objects.get(name='Tony Stark')

# Returns error if not found - use try/except
try:
    hero = IronMan.objects.get(id=999)
except IronMan.DoesNotExist:
    print("Hero not found")
```

---

## Lookup Options Reference

| Lookup | Example | Meaning |
|--------|---------|---------|
| `exact` (default) | `filter(age=25)` | Age equals 25 |
| `iexact` | `filter(name__iexact='tony')` | Case-insensitive equals |
| `contains` | `filter(name__contains='on')` | Contains "on" |
| `icontains` | `filter(name__icontains='on')` | Contains "on" (case-insensitive) |
| `gt` | `filter(age__gt=25)` | Age > 25 |
| `gte` | `filter(age__gte=25)` | Age >= 25 |
| `lt` | `filter(age__lt=25)` | Age < 25 |
| `lte` | `filter(age__lte=25)` | Age <= 25 |
| `startswith` | `filter(name__startswith='T')` | Starts with "T" |
| `istartswith` | `filter(name__istartswith='t')` | Case-insensitive starts with |
| `endswith` | `filter(name__endswith='y')` | Ends with "y" |
| `iendswith` | `filter(name__iendswith='Y')` | Case-insensitive ends with |
| `range` | `filter(age__range=[20, 30])` | Age between 20-30 |
| `in` | `filter(gender__in=['M', 'F'])` | Gender in list |
| `isnull` | `filter(hobby__isnull=True)` | hobby is NULL |

---

## Combining Filters with Q Objects

```python
from django.db.models import Q

# OR condition (not possible with filter alone)
heroes = IronMan.objects.filter(
    Q(name__icontains='iron') | Q(hobby__icontains='fighting')
)

# AND condition (explicit)
heroes = IronMan.objects.filter(
    Q(gender='M') & Q(age__gte=25)
)

# NOT condition
heroes = IronMan.objects.filter(~Q(gender='F'))

# Complex
heroes = IronMan.objects.filter(
    Q(gender='M', age__gte=25) | Q(name__icontains='Iron')
)
```

---

## Ordering Results

```python
# Order by age (ascending)
heroes = IronMan.objects.all().order_by('age')

# Order by age (descending)
heroes = IronMan.objects.all().order_by('-age')

# Multiple fields
heroes = IronMan.objects.all().order_by('gender', '-age')

# In model's Meta class
class IronMan(models.Model):
    name = models.CharField(max_length=100)
    
    class Meta:
        ordering = ['-created_at']
```

---

## Slicing Results

```python
# Get first 5
heroes = IronMan.objects.all()[:5]

# Get 5-10 (skip first 5, take 5)
heroes = IronMan.objects.all()[5:10]

# Get first
first_hero = IronMan.objects.all().first()

# Get last
last_hero = IronMan.objects.all().last()

# Get first if exists
hero = IronMan.objects.filter(gender='M').first()
```

---

## Count & Exists

```python
# Count
count = IronMan.objects.filter(gender='M').count()

# Check if exists (more efficient than count > 0)
exists = IronMan.objects.filter(age__gte=25).exists()

# Get or None
hero = IronMan.objects.filter(name='Tony').first()  # Returns None if not found
```

---

## Aggregation

```python
from django.db.models import Count, Sum, Avg, Max, Min

# Count
total = IronMan.objects.count()

# Count by gender
counts = IronMan.objects.values('gender').annotate(total=Count('id'))

# Average age
avg_age = IronMan.objects.aggregate(Avg('age'))['age__avg']

# Multiple aggregates
stats = IronMan.objects.aggregate(
    total=Count('id'),
    avg_age=Avg('age'),
    max_age=Max('age'),
    min_age=Min('age')
)
```

---

## Querying Related Objects

### Foreign Key
```python
# Get all reviews for hero 1
reviews = Review.objects.filter(ironman_id=1)
reviews = Review.objects.filter(ironman__id=1)

# Get reviews where hero name contains "Iron"
reviews = Review.objects.filter(ironman__name__icontains='Iron')

# Get heroes with any review
heroes_with_reviews = IronMan.objects.filter(review__isnull=False)
```

### Reverse Foreign Key
```python
# Get hero
hero = IronMan.objects.get(id=1)

# Get all reviews for this hero
reviews = hero.review_set.all()
reviews = Review.objects.filter(ironman=hero)

# Count reviews
count = hero.review_set.count()

# With related_name='reviews'
reviews = hero.reviews.all()
```

### Many-to-Many
```python
# Get all heroes with a power
heroes = IronMan.objects.filter(powers__id=5)

# Get heroes with multiple powers
heroes = IronMan.objects.filter(
    powers__in=[1, 2, 3]
).distinct()

# Get power with heroes
power = Power.objects.prefetch_related('ironman_set')
```

---

## Optimization - select_related() & prefetch_related()

### Problem: N+1 Queries
```python
# This creates N+1 queries (1 for reviews, N for each hero)
reviews = Review.objects.all()
for review in reviews:
    print(review.ironman.name)  # Extra query for each!
```

### Solution: select_related()
```python
# This creates 1 query with JOIN
reviews = Review.objects.select_related('ironman')
for review in reviews:
    print(review.ironman.name)  # No extra queries!
```

### Solution: prefetch_related()
```python
# For ManyToMany and reverse FK
heroes = IronMan.objects.prefetch_related('reviews')
for hero in heroes:
    for review in hero.reviews.all():  # No extra queries!
        print(review.comment)
```

---

## Real-World Example: Hero Filtering in View

```python
def filter_heroes(request):
    heroes = IronMan.objects.all()
    
    # Filter by name
    name = request.GET.get('name')
    if name:
        heroes = heroes.filter(name__icontains=name)
    
    # Filter by gender
    gender = request.GET.get('gender')
    if gender:
        heroes = heroes.filter(gender=gender)
    
    # Filter by age range
    min_age = request.GET.get('min_age')
    if min_age:
        heroes = heroes.filter(age__gte=int(min_age))
    
    max_age = request.GET.get('max_age')
    if max_age:
        heroes = heroes.filter(age__lte=int(max_age))
    
    # Order by
    order_by = request.GET.get('order_by', '-created_at')
    heroes = heroes.order_by(order_by)
    
    # Pagination (show 10 per page)
    page = request.GET.get('page', 1)
    start = (int(page) - 1) * 10
    heroes = heroes[start:start+10]
    
    return render(request, 'heroes.html', {'heroes': heroes})
```

---

## Summary

✅ `objects.all()` - Get all records
✅ `objects.filter()` - Get matching records
✅ `objects.exclude()` - Get non-matching records
✅ `objects.get()` - Get single record
✅ Use lookup operators (\_\_gt, \_\_icontains, \_\_range, etc)
✅ Chain filters for complex conditions
✅ Use `Q` objects for OR/NOT operations
✅ Use `select_related()` for ForeignKey
✅ Use `prefetch_related()` for ManyToMany
✅ Order, slice, count, aggregate as needed
