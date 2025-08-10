from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify



# Create your models here.

# news_post / RTICLE
# TITTLE, content , summary
# author- USERVNAME
# published_date - date
# category
# tags
# image / thumbnail
# url / slug
# status - published, draft, archived
# commennts - related to the post
# likes and reactions




# user table
# category table
# tags table
# comments table
# likes table
# reactions table


# ------------ Category Model ------------
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    def __str__(self):
        return self.name
    
    
# ------------ tags Model ------------
class Tag(models.Model):
    tagname = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
    
    
    # ------------ Article Model ------------
class Article(models.Model):
        
        STATUS_CHOICES = (
            ('draft', 'Draft'),
            ('published', 'Published'),
            ('archived', 'Archived'),
        )
        title = models.CharField(max_length=200)
        slug = models.SlugField(unique=True, blank=True)
        summary = models.TextField(blank=True)
        content = models.TextField()
        image = models.ImageField(upload_to='articles/', blank=True, null=True)
        category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='articles')
        tags = models.ManyToManyField(Tag, related_name='articles', blank=True)
        author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='articles')
        status = models.CharField(max_length=20, choices= STATUS_CHOICES, default='draft')
        published_at = models.DateTimeField(null=True, blank=True)
        updated_at = models.DateTimeField(auto_now=True)
        def save(self, *args, **kwargs):
         if not self.slug: 
            self.slug= slugify(self.title)
         super().save(*args, **kwargs)
        def _str_(self):
         return self.title


# ------------ Profile Model ------------
class Profile(models.Model):
    ROLE_CHOICES = (
        ('reader', 'Reader'),
        ('reporter', 'Reporter'),
        ('editor', 'Editor'),
        ('admin', 'Admin'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=50, choices= ROLE_CHOICES, default='reader')
    bio = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return f'{self.user.username} Profile'
    
    
    # ------------ Comment Model ------------
class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=True)

    def _str_(self):
        return f"Comment by {self.user.username} on {self.article.title}"


# ------------ Like Model ------------
class Like(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('article', 'user')

    def _str_(self):
        return f"{self.user.username} likes {self.article.title}"


# ------------ Reaction Model ------------
class Reaction(models.Model):
    REACTION_CHOICES = [
        ('like', 'Like'),
        ('love', 'Love'),
        ('wow', 'Wow'),
        ('angry', 'Angry'),
        ('sad', 'Sad'),
    ]

    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='reactions')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    reaction_type = models.CharField(max_length=10, choices=REACTION_CHOICES)

    class Meta:
        unique_together = ('article', 'user')

    def _str_(self):
        return f"{self.user.username} reacted '{self.reaction_type}' on {self.article.title}"