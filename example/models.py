from django.db import models


class Turtle(models.Model):
    mama = models.ForeignKey(
        "self", related_name="+", null=True, on_delete=models.SET_NULL
    )
    dada = models.ForeignKey(
        "self", related_name="+", null=True, on_delete=models.SET_NULL
    )

    class Meta:
        constraints = [
            models.CheckConstraint(
                name="%(app_label)s_%(class)s_mama_not_dada",
                condition=~models.Q(mama=models.F("dada_id")),
            ),
        ]
