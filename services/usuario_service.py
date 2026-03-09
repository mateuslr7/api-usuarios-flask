from models import Usuario

def listar_usuarios(page, limit, nome=None, email=None):

    query = Usuario.query

    if nome:
        query = query.filter(Usuario.nome.ilike(f"%{nome}%"))

    if email:
        query = query.filter(Usuario.email.ilike(f"%{email}%"))

    return query.paginate(page=page, per_page=limit, error_out=False)