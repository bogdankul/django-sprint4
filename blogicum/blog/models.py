from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class PublishedItem(models.Model):
    is_published = models.BooleanField(
        'Опубликовано', default=True,
        help_text='Снимите отметку, чтобы скрыть запись.',
    )
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    class Meta:
        abstract = True


class Category(PublishedItem):
    title = models.CharField('Заголовок', max_length=256)
    description = models.TextField('Описание')
    slug = models.SlugField('Идентификатор', unique=True)

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.title


class Location(PublishedItem):
    name = models.CharField('Название места', max_length=256)

    class Meta:
        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'

    def __str__(self):
        return self.name


class Post(PublishedItem):
    title = models.CharField('Заголовок', max_length=256)
    text = models.TextField('Текст')
    pub_date = models.DateTimeField(
        'Дата и время публикации',
        help_text='Будущая дата позволяет отложить публикацию.',
    )
    author = models.ForeignKey(
        User, on_delete=models.CASCADE,
        related_name='publications', verbose_name='Автор',
    )
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True,
        related_name='publications', verbose_name='Категория',
    )
    location = models.ForeignKey(
        Location, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='publications', verbose_name='Местоположение',
    )
    image = models.ImageField(
        'Изображение', upload_to='post_images/', blank=True,
    )

    class Meta:
        ordering = ('-pub_date', '-pk')
        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'

    def __str__(self):
        return self.title


class Comment(models.Model):
    post = models.ForeignKey(
        Post, on_delete=models.CASCADE,
        related_name='responses', verbose_name='Публикация',
    )
    author = models.ForeignKey(
        User, on_delete=models.CASCADE,
        related_name='responses', verbose_name='Автор',
    )
    text = models.TextField('Комментарий')
    created_at = models.DateTimeField('Создан', auto_now_add=True)

    class Meta:
        ordering = ('created_at', 'pk')
        verbose_name = 'комментарий'
        verbose_name_plural = 'Комментарии'

    def __str__(self):
        return self.text[:50]
