from django.db import models
from django.utils.text import slugify
from django.urls import reverse


class Category(models.TextChoices):
    UZB = "ozbekiston", "O‘zbekiston"
    WORLD = "jahon", "Jahon"
    ECON = "iqtisodiyot", "Iqtisodiyot"
    SPORT = "sport", "Sport"
    TECH = "fantexnika", "Fan-texnika"
    ARTICLE = "maqola", "Maqola"   # 👈 qo‘shildi


# 🔹 Oddiy yangiliklar modeli
class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="Sarlavha")
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category = models.CharField(max_length=20, choices=Category.choices, verbose_name="Kategoriya")
    image = models.ImageField(upload_to="posts/", blank=True, null=True, verbose_name="Rasm")
    video_url = models.URLField(blank=True, null=True, help_text="YouTube yoki boshqa video havola (ixtiyoriy)")
    body = models.TextField(verbose_name="Matn")
    is_featured = models.BooleanField(default=False, help_text="Asosiy yangilik (bosh sahifada tepada chiqadi)")
    views = models.PositiveIntegerField(default=0, editable=False, verbose_name="Ko‘rishlar soni")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Yangilik"
        verbose_name_plural = "Yangiliklar"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)

        if self.is_featured:
            Post.objects.filter(is_featured=True).exclude(pk=self.pk).update(is_featured=False)

        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("post_detail", args=[self.slug])

    def get_embed_url(self):
        if not self.video_url:
            return None

        url = self.video_url
        if "youtube.com/watch" in url:
            video_id = url.split("watch?v=")[-1].split("&")[0]
            return f"https://www.youtube.com/embed/{video_id}"
        if "youtu.be/" in url:
            video_id = url.split("youtu.be/")[-1].split("?")[0]
            return f"https://www.youtube.com/embed/{video_id}"
        return url

    def __str__(self):
        return self.title


# 🔹 Maqolalar modeli
class Article(models.Model):
    title = models.CharField(max_length=250, verbose_name="Sarlavha")
    slug = models.SlugField(max_length=270, unique=True, blank=True)
    author = models.CharField(max_length=120, verbose_name="Muallif")   # 👈 oddiy ism-familya
    category = models.CharField(
        max_length=20,
        choices=Category.choices,
        default=Category.ARTICLE,   # endi mavjud
        editable=False,             # doim "maqola"
        verbose_name="Kategoriya"
    )
    image = models.ImageField(upload_to="articles/", blank=True, null=True, verbose_name="Rasm")
    body = models.TextField(verbose_name="Matn")
    views = models.PositiveIntegerField(default=0, editable=False, verbose_name="Ko‘rishlar soni")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Maqola"
        verbose_name_plural = "Maqolalar"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("article_detail", args=[self.slug])

    def __str__(self):
        return self.title
