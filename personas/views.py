from django.shortcuts import render, get_object_or_404
from .models import Persona


def lista_personas(request):
    personas = Persona.objects.all()

    return render(request, 'lista_personas.html', {
        'personas': personas
    })


def detalle_persona(request, persona_id):
    persona = get_object_or_404(Persona, id=persona_id)

    return render(request, 'detalle_persona.html', {
        'persona': persona
    })
