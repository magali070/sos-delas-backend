from django.db import models
from django.contrib.auth.models import User


class PerfilUsuario(models.Model):
    TIPO_USUARIO = [
        ('USUARIA', 'Usuária Comum'),
        ('APOIO', 'Equipe de Apoio / Voluntária'),
        ('ADMIN', 'Administrador'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    tipo = models.CharField(max_length=10, choices=TIPO_USUARIO, default='USUARIA')
    telefone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} ({self.get_tipo_display()})"


class SolicitacaoApoio(models.Model):
    STATUS_CHOICES = [
        ('PENDENTE', 'Pendente'),
        ('EM_ATENDIMENTO', 'Em Atendimento'),
        ('CONCLUIDO', 'Concluído'),
    ]

    usuaria = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='chamados')
    nome_identificacao = models.CharField(max_length=100, default="Anônimo")
    mensagem = models.TextField()
    data_envio = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDENTE')

    def __str__(self):
        return f"Chamado #{self.id} - {self.status}"


class ArtigoConteudo(models.Model):
    TIPO_CONTEUDO = [
        ('DICA', 'Dica de Bem-Estar'),
        ('LIVRO', 'Resenha de Livro'),
        ('ARTIGO', 'Artigo Informativo'),
    ]

    titulo = models.CharField(max_length=200)
    tipo = models.CharField(max_length=10, choices=TIPO_CONTEUDO, default='DICA')
    conteudo = models.TextField()
    autor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='artigos_publicados')
    data_publicacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} ({self.get_tipo_display()})"


class ContatoEmergenciaGlobal(models.Model):
    nome_servico = models.CharField(max_length=100) # Ex: Ligue 180, Polícia Militar (190)
    numero_telefone = models.CharField(max_length=20)
    descricao = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        verbose_name = "Contato de Emergência Global"
        verbose_name_plural = "Contatos de Emergência Globais"

    def __str__(self):
        return f"{self.nome_servico} - {self.numero_telefone}"


class PaginaInstitucional(models.Model):
    chave = models.CharField(max_length=50, unique=True) # Ex: 'sobre_nos'
    titulo = models.CharField(max_length=150)
    texto = models.TextField()
    ultima_atualizacao = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.titulo


class LinkUtilOuvidoria(models.Model):
    nome_orgao = models.CharField(max_length=100) # Ex: Fala.BR
    url = models.URLField()
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome_orgao