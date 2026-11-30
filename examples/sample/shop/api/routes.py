from shop.api import auth, schemas
from shop.billing import invoices
from shop.inventory import stock
from shop.legacy import adapter
from shop.orders import service

ROUTES = [auth, schemas, invoices, stock, adapter, service]
