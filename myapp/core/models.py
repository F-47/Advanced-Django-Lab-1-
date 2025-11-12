from django.db import models

# Create your models here.

# class User(models.Model):
#     id = models.IntegerField(primary_key=True)

# class Movie(models.Model):
#     title = models.CharField(max_length=255)
#     year = models.IntegerField()
#     genres = models.CharField(max_length=255)

# class Rating(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
#     rating = models.FloatField()
#     timestamp = models.DateTimeField()

# class Tag(models.Model):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
#     tag = models.CharField(max_length=255)
#     timestamp = models.DateTimeField()

# for lab 2 

class Movie(models.Model):
    title = models.CharField(max_length=255, db_index=True)
    year = models.IntegerField(db_index=True)
    genres = models.CharField(max_length=255)

class User(models.Model):
    id = models.IntegerField(primary_key=True)

class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_index=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, db_index=True)
    rating = models.FloatField()
    timestamp = models.DateTimeField()

class Tag(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, db_index=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, db_index=True)
    tag = models.CharField(max_length=255)
    timestamp = models.DateTimeField()

