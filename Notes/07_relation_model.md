# Django Model Relationships - Complete Guide

## Three Types of Relationships

### 1. One-to-Many (ForeignKey)

**Concept**: One hero can have many reviews
- Hero has one ID, but can receive many reviews
- Review belongs to exactly one hero
- Use `ForeignKey` in the "many" side model

**Example**:
```python
class IronMan(models.Model):
    name = models.CharField(max_length=100)

class Review(models.Model):
    ironman = models.ForeignKey(IronMan, on_delete=models.CASCADE)
    # on_delete=CASCADE: Delete reviews when hero is deleted
    reviewer_name = models.CharField(max_length=100)
    rating = models.IntegerField(choices=RATING_CHOICES)
    comment = models.TextField()
```

**Query Examples**:
```python
# Get all reviews for a hero
reviews = Review.objects.filter(ironman_id=1)

# Get hero with related reviews
hero = IronMan.objects.get(id=1)
hero_reviews = hero.review_set.all()

# Count reviews
review_count = hero.review_set.count()

# Access in template
{% for review in hero.review_set.all %}
    {{ review.comment }}
{% endfor %}
```

**on_delete Options**:
- `CASCADE` - Delete related objects too
- `SET_NULL` - Set to NULL (requires `null=True`)
- `SET_DEFAULT` - Set to default value
- `PROTECT` - Prevent deletion
- `DO_NOTHING` - Do nothing

---

### 2. One-to-One (OneToOneField)

**Concept**: One hero has exactly one profile
- Used when relationship is 1:1
- Use `OneToOneField`

**Example**:
```python
class IronMan(models.Model):
    name = models.CharField(max_length=100)

class IronManProfile(models.Model):
    ironman = models.OneToOneField(
        IronMan,
        on_delete=models.CASCADE,
        primary_key=True
    )
    bio = models.TextField()
    website = models.URLField()
```

**Query Examples**:
```python
# Get profile for hero
hero = IronMan.objects.get(id=1)
bio = hero.ironmanprofile.bio

# Get hero from profile
profile = IronManProfile.objects.get(ironman_id=1)
hero_name = profile.ironman.name
```

---

### 3. Many-to-Many (ManyToManyField)

**Concept**: A hero can have many powers, and a power can belong to many heroes
- Use when both sides can have multiple relationships
- Use `ManyToManyField`

**Example**:
```python
class Power(models.Model):
    name = models.CharField(max_length=100)

class IronMan(models.Model):
    name = models.CharField(max_length=100)
    powers = models.ManyToManyField(Power)
```

**Query Examples**:
```python
# Get all powers for a hero
hero = IronMan.objects.get(id=1)
hero_powers = hero.powers.all()

# Add power
hero.powers.add(power_id)

# Remove power
hero.powers.remove(power_id)

# Clear all powers
hero.powers.clear()

# Check if has power
hero.powers.filter(id=5).exists()

# Count powers
power_count = hero.powers.count()

# Get heroes with a specific power
heroes = IronMan.objects.filter(powers__id=5)
```

---

## Related Names

**Problem**: How to go from Review → Hero → Reviews (reverse relation)?

**Solution**: Use `related_name`

```python
class Review(models.Model):
    ironman = models.ForeignKey(
        IronMan,
        on_delete=models.CASCADE,
        related_name='reviews'  # Access reviews from hero object
    )
    comment = models.TextField()
```

**Usage**:
```python
hero = IronMan.objects.get(id=1)

# With related_name='reviews':
reviews = hero.reviews.all()  # Much cleaner!

# Without related_name:
reviews = hero.review_set.all()  # Default naming
```

---

## select_related() vs prefetch_related()

**Problem**: Database query efficiency with relationships

### select_related() - For ForeignKey & OneToOne
```python
# Without optimization - Multiple queries
reviews = Review.objects.all()
for review in reviews:
    print(review.ironman.name)  # Extra query for each review!

# With optimization - Single query
reviews = Review.objects.select_related('ironman')
for review in reviews:
    print(review.ironman.name)  # No extra queries!
```

### prefetch_related() - For ManyToMany & Reverse ForeignKey
```python
# Without optimization
heroes = IronMan.objects.all()
for hero in heroes:
    powers = hero.powers.all()  # Extra query for each hero!

# With optimization
heroes = IronMan.objects.prefetch_related('powers')
for hero in heroes:
    powers = hero.powers.all()  # No extra queries!
```

---

## Advanced: Through Model

When you need extra data on the relationship itself:

```python
class HeroPower(models.Model):
    hero = models.ForeignKey(IronMan, on_delete=models.CASCADE)
    power = models.ForeignKey(Power, on_delete=models.CASCADE)
    acquired_year = models.IntegerField()  # Extra data
    proficiency_level = models.IntegerField()  # Extra data
    
    class Meta:
        unique_together = [['hero', 'power']]

class IronMan(models.Model):
    name = models.CharField(max_length=100)
    powers = models.ManyToManyField(Power, through=HeroPower)
```

**Query**:
```python
# Get power with extra info
hero = IronMan.objects.get(id=1)
hero_power = HeroPower.objects.get(hero=hero, power_id=5)
print(hero_power.acquired_year)
```

---

## Admin Panel Configuration

### Display Related Data

**In admin.py**:
```python
class ReviewInline(admin.TabularInline):
    model = Review
    extra = 1

class IronManAdmin(admin.ModelAdmin):
    inlines = [ReviewInline]  # Show reviews inside hero edit page
    list_display = ['name', 'get_review_count']
    
    def get_review_count(self, obj):
        return obj.reviews.count()
    get_review_count.short_description = 'Reviews'

admin.site.register(IronMan, IronManAdmin)
admin.site.register(Review, ReviewAdmin)
```

---

## Summary

✅ One-to-Many = ForeignKey (in "many" side)
✅ One-to-One = OneToOneField 
✅ Many-to-Many = ManyToManyField
✅ Use `related_name` for clean reverse access
✅ Use `select_related()` for ForeignKey optimization
✅ Use `prefetch_related()` for ManyToMany optimization
✅ Use `through` model for extra relationship data
✅ Use `on_delete` to handle deletion properly

