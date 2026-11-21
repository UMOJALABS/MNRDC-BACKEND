from django.db import migrations, models


def add_ordre_column_if_missing(apps, schema_editor):
    table = "musee_imageobjet"
    with schema_editor.connection.cursor() as cursor:
        columns = {
            column.name
            for column in schema_editor.connection.introspection.get_table_description(cursor, table)
        }
    if "ordre" in columns:
        return

    ImageObjet = apps.get_model("musee", "ImageObjet")
    schema_editor.add_field(
        ImageObjet,
        ImageObjet._meta.get_field("ordre"),
    )


class Migration(migrations.Migration):
    dependencies = [
        ("musee", "0009_objet_images"),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(
            database_operations=[migrations.RunPython(add_ordre_column_if_missing, migrations.RunPython.noop)],
            state_operations=[
                migrations.AddField(
                    model_name="imageobjet",
                    name="ordre",
                    field=models.PositiveIntegerField(default=0),
                ),
            ],
        ),
    ]
