# Daily Diet API

## Create Databse from flask shell

```(sh)
db.create_all();
db.session.commit();
```

## Create a user admin in flask shell

```(sh)
import bcrypt
user = User(username='admin', role='admin', password= bcrypt.hashpw(str.encode('admin'), bcrypt.gensalt()).decode('utf-8'))
db.session.add(user)
db.session.commit()
```
