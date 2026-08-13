from django.contrib import admin
from .models import (
    PerfilUsuario, 
    SolicitacaoApoio, 
    ArtigoConteudo, 
    ContatoEmergenciaGlobal, 
    PaginaInstitucional, 
    LinkUtilOuvidoria
)


admin.site.register(PerfilUsuario)
admin.site.register(SolicitacaoApoio)
admin.site.register(ArtigoConteudo)


admin.site.register(ContatoEmergenciaGlobal)
admin.site.register(PaginaInstitucional)
admin.site.register(LinkUtilOuvidoria)