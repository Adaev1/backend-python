from django.db import migrations


def create_mock_data(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Post = apps.get_model('blog', 'Post')
    Comment = apps.get_model('blog', 'Comment')

    user1 = User.objects.create(username='ivan', email='ivan@mail.ru')
    user2 = User.objects.create(username='maria', email='maria@mail.ru')
    user3 = User.objects.create(username='alex', email='alex@mail.ru')

    post1 = Post.objects.create(author=user1, title='Первый пост', text='Текст первого поста')
    post2 = Post.objects.create(author=user2, title='Второй пост', text='Текст второго поста')
    post3 = Post.objects.create(author=user1, title='Третий пост', text='Текст третьего поста')

    Comment.objects.create(author=user2, post=post1, text='Отличный пост!')
    Comment.objects.create(author=user3, post=post1, text='Согласен')
    Comment.objects.create(author=user1, post=post2, text='Интересно')
    Comment.objects.create(author=user3, post=post3, text='Спасибо за пост')


def delete_mock_data(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    User.objects.filter(username__in=['ivan', 'maria', 'alex']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('blog', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_mock_data, delete_mock_data),
    ]
