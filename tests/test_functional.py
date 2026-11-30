import pytest

from src.manager import Manager
from src.models import Parameters, ApartmentSettlement, TenantSettlement
from src.models import Bill

def test_apartment_costs_with_optional_parameters():
    parameters =  Parameters()
    manager = Manager(Parameters())
    
    apart_cost = manager.get_apartment_costs("apart-polanka", 2025, 1)
    settlement_cost = manager.get_settlement("apart-polanka", 2025, 1)
    tenant_cost = manager.create_tenants_settlements(settlement_cost)
    
    total_tenants_due = sum(ts.total_due_pln for ts in tenant_cost)
    assert total_tenants_due == pytest.approx(apart_cost)
    
def test_deposit_check():
    parameters = Parameters()
    manager = Manager(Parameters())
    
    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2025-03-15',
        settlement_year=2025,
        settlement_month=2,
        amount_pln=3000.0,
        type='deposit'
    ))

    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2024-03-15',
        settlement_year=2024,
        settlement_month=2,
        amount_pln=2900.0,
        type='deposit'
    ))

    manager.bills.append(Bill(
        apartment='apart-polanka',
        date_due='2024-02-02',
        settlement_year=2024,
        settlement_month=1,
        amount_pln=2800.0,
        type='deposit'
    ))
    
    assert manager.check_deposits() is True

