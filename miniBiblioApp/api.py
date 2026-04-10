import datetime
from typing import List, Optional

from ninja import NinjaAPI, Schema

from .models import Llibre

api = NinjaAPI()


class LlibreOut(Schema):
    id: int
    titol: str
    autor: str
    data_edicio: datetime.date
    resum: Optional[str] = None


@api.get("/llibres", response=List[LlibreOut])
@api.get("/llibres/", response=List[LlibreOut])
def obtenir_llibres(request):
    return Llibre.objects.all()

