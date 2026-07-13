class TenantManager:
    def __init__(self):
        self.tenants = {}

    def create_tenant(self, tenant_id: str, name: str = None):
        self.tenants[tenant_id] = {"name": name, "namespace": f"tenant_{tenant_id}"}
        return self.tenants[tenant_id]

    def list_tenants(self):
        return self.tenants
