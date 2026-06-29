from sqlalchemy import create_engine
def get_engine():
    user = "root"
    password = "Xcet3661"
    host = "localhost"
    db = "olist_ecommerce"

    engine = create_engine(
        f"mysql+pymysql://{user}:{password}@{host}/{db}"
    )
    
    return engine