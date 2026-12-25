from keyword import iskeyword, issoftkeyword

for nombre in ("nota_final", "class", "match"):
    es_nombre = nombre.isidentifier()
    print(nombre, es_nombre, iskeyword(nombre),
          issoftkeyword(nombre))
