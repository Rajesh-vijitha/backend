# app/routers/invoice_router.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas
from app.schemas import invoice_schema

from app.database import get_db

router = APIRouter(
    prefix="/invoice",
    tags=["Invoice"]
)

# ✅ Create invoice
@router.post("/", response_model=schemas.invoice_schema.InvoiceResponse)
def create_invoice(invoice: schemas.invoice_schema.InvoiceCreate, db: Session = Depends(get_db)):
    new_invoice = models.invoice.Invoice(**invoice.model_dump())
    db.add(new_invoice)
    db.commit()
    db.refresh(new_invoice)
    return new_invoice

# ✅ Get all invoices
@router.get("/", response_model=list[schemas.invoice_schema.InvoiceResponse])
def get_invoices(db: Session = Depends(get_db)):
    invoices = db.query(models.invoice.Invoice).all()
    return invoices

# ✅ Get invoice by ID
@router.get("/{invoice_id}", response_model=schemas.invoice_schema.InvoiceResponse)
def get_invoice(invoice_id: int, db: Session = Depends(get_db)):
    invoice = db.query(models.invoice.Invoice).filter(models.invoice.Invoice.invoice_id == invoice_id).first()
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return invoice
