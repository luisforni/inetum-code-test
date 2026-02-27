def cleanemail(email):
    email = email.strip()
    email = email.lower()

    try:
        user, domain = email.split('@')
    except ValueError:
        return email
    
    if domain == 'gmail.com':
        user = user.replace('.', '')
        user = user.split('+')[0]
    
    return f"{user}@{domain}"

if __name__ == "__main__":
    print(cleanemail('the.A.team@hotmail.com'))
    print(cleanemail('the.A.team@gmail.com'))
    print(cleanemail('the.A.team+anibal.smith@gmail.com'))
    print(cleanemail('theateam@yahoo.es'))