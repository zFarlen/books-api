from django.db import models


class Book(models.Model):
    GENRE_CHOICES = [
        ('ficcao', 'Ficção'),
        ('romance', 'Romance'),
        ('terror', 'Terror'),
        ('biografia', 'Biografia'),
        ('ciencia', 'Ciência'),
        ('historia', 'História'),
        ('outro', 'Outro'),
    ]

    title = models.CharField(max_length=200, verbose_name='Título')
    author = models.CharField(max_length=100, verbose_name='Autor')
    genre = models.CharField(
        max_length=20,
        choices=GENRE_CHOICES,
        default='outro',
        verbose_name='Gênero'
    )
    year = models.IntegerField(verbose_name='Ano de publicação')
    pages = models.IntegerField(verbose_name='Número de páginas')
    available = models.BooleanField(default=True, verbose_name='Disponível')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['title']
        verbose_name = 'Livro'
        verbose_name_plural = 'Livros'

    def __str__(self):
        return f'{self.title} - {self.author}'
