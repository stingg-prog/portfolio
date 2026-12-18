from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_resumeupload'),
    ]

    operations = [
        migrations.AlterField(
            model_name='project',
            name='image',
            field=models.CharField(
                default='assets/syafra.png',
                help_text='Static relative image path inside core/static/ (e.g., assets/syafra.png)',
                max_length=300,
            ),
        ),
    ]
