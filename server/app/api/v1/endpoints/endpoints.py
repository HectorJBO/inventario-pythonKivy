from server.main import apimain
from server.app.infrastructure.database.models import Product, Venta, session
from fastapi import HTTPException


@apimain.get("/")
def home():
    return{"message": "Bienvenido a Moto Servicios A y N API"}

@apimain.get("/product")
def lista_productos():
    return session.query(Product).all()

@apimain.get("/product/{product_id}")
def obtener_producto(product_id: int):
    producto = session.query(Product).filter(Product.id == product_id).first()
    if producto is None:
        raise HTTPException(status_code=200, detail="Producto no encontrado")
    else:
        return producto