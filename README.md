# simple-python-script-to-connect-in-db

Antes de rodar o código é preciso criar o arquivo .env e configurar com os valores corretos. O .env.example mostra um exemplo de como deveria ser.

Para criar o ambiente virtual, instalar os pacotes necessários e rodar o código.
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Para sair do virtual enviroment

```bash
deactivate
```

Para fazer querys basta utilizar um comando de execute dentro do with presente no main.py, ficando parecido ao exemplo abaixo:

```python
if __name__ == "__main__":
  # usa configurações do .env via config.get_db_config()
  cfg = get_db_config()

  # exemplo de uso seguro com context manager
  with PostgresDB(**cfg) as db:
    print("Conectado?" , db.is_connected())
    base = db.execute("SELECT * FROM base_dados")
    print("Base: ", base)
```
