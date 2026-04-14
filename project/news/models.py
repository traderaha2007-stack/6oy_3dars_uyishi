from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):

        return self.name

    def __repr__(self):

        return f"<Category(name='{self.name}')>"

class News(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    author = models.CharField(max_length=100)
    views_count = models.PositiveIntegerField(default=0)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    def __repr__(self):
        return f"<News(id={self.id}, title='{self.title[:20]}...')>"