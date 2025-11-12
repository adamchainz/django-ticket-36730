from example.forms import TurtleForm
from example.models import Turtle

Turtle.objects.all().delete()
mama = Turtle.objects.create()
dada = Turtle.objects.create()
baby = Turtle.objects.create(mama=mama, dada=dada)

print(f"{baby.mama_id=}, {baby.dada_id=}")

form = TurtleForm(
    instance=baby,
    data={
        "mama": str(mama.id),
        # Leaving this field blank means it should be excluded from constraint
        # validation
        "dada": "",
    },
)
print(f"{form.is_valid()=}")
print(f"{form.errors=}")
print(f"{form.cleaned_data=}")
