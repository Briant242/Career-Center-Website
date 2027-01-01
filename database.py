from sqlalchemy import create_engine, text

db_string = 'mysql+pymysql://2k4CnGsu3q5hqts.root:ICkzFDImK0ndVWwX@gateway01.ap-northeast-1.prod.aws.tidbcloud.com:4000/test?ssl_ca=/etc/ssl/certs/ca-certificates.crt&ssl_verify_cert=true&ssl_verify_identity=true'

engine = create_engine(db_string, echo=True)

def load_data():
    with engine.connect() as conn:
        result = conn.execute(text('select * from jobs'))
        jobs = [ dict(x) for x in result.mappings().all() ]
    return jobs