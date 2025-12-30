from app import app, db, Authority
from werkzeug.security import generate_password_hash

with app.app_context():
    target_email = "nandasourav766@Gov.com"
    user = Authority.query.filter_by(email=target_email).first()
    
    if user:
        new_pass = "123456"
        user.password = generate_password_hash(new_pass)
        db.session.commit()
        print(f"SUCCESS: Password for {target_email} has been reset to '{new_pass}'")
        print(f"Details -> ID: {user.id}, Role: {user.role}, Block: {user.block}")
    else:
        print(f"ERROR: User {target_email} not found in Authority table.")
