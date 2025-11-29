from django.db import models
from django.contrib.auth.models import User


class Author(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_rating = models.IntegerField(default=0)

    def update_rating(self):
        articles_rating = 0
        articles = Post.objects.filter(author=self)
        for article in articles:
            articles_rating += article.rating * 3

        comments_rating = 0
        comments = Comment.objects.filter(user=self.user)
        for comment in comments:
            comments_rating += comment.rating

        author_comments_sum = 0
        for article in articles:
            article_comment = Comment.objects.filter(post=article)
            for comment_rating in article_comment:
                author_comments_sum += comment_rating.rating

        total_rating = articles_rating + comments_rating + author_comments_sum

        self.user_rating = total_rating
        self.save()

        return total_rating


class Category(models.Model):
    name = models.CharField(max_length=124, unique=True)


class Post(models.Model):
    ARTICLE = 'AR'
    NEWS = 'NW'
    POST_TYPES = [
        (ARTICLE, 'Статья'),
        (NEWS, 'Новость')
    ]
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    article_or_news = models.CharField(
        max_length=2,
        choices=POST_TYPES,
        default=ARTICLE
    )
    creation_time = models.DateTimeField(auto_now_add=True)
    categories = models.ManyToManyField(Category, through='PostCategory')
    title = models.CharField(max_length=255)
    text = models.TextField()
    rating = models.IntegerField(default=0)

    def __str__(self):
        return self.title

    def like(self):
        self.rating += 1
        self.save()

    def dislike(self):
        self.rating -= 1
        self.save()

    def preview(self):
        return self.text[:124] + '...' if len(self.text) > 124 else self.text


class PostCategory(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    creation_time = models.DateTimeField(auto_now_add=True)
    rating = models.IntegerField(default=0)

    def like(self):
        self.rating += 1
        self.save()

    def dislike(self):
        self.rating -= 1
        self.save()
