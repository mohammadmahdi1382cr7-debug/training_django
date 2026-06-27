from django.shortcuts import render
from django.http import HttpResponse

def faceNanegholam(request):

    context = {
        "title": "danger!!!",
        "h1": "wellcome to mashgholam home",
        "p1": "you are here to hear the NaneGholam stories!!!"
    }

    return render(request, "NaneGholam/faceNanegholam.html", context)