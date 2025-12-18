class Employee:
    def __init__(self, name, id, phone, email, employee_type, start_of_work, end_of_work):
        self.name = name
        self.id = id
        self.phone = phone
        self.email = email
        self.employee_type = employee_type
        self.start_of_work = start_of_work
        self.end_of_work = end_of_work
        self.Payslip = []

    def add_payslip(self, payslip:int):
        if(self.employee_type == "Manager"):
            payslip = payslip * 1.2  # Managers get 20% more
        elif(self.employee_type == "Intern"):
            payslip = payslip * 0.8  # Interns get 20% less
        else:
            payslip = payslip  # Regular employees get standard pay
                                                          
        self.Payslip.append(payslip)

    def get_SumPayslip(self):
        return sum(self.Payslip)
    
    def __str__(self):
        
        return f"Employee Name: {self.name}, Email: {self.email}, Hours: {self.start_of_work} - {self.end_of_work}"
    def __repr__(self):
        return f"Employee({self.name},{self.id},{self.phone} {self.email}, {self.start_of_work} - {self.end_of_work})"
    
    
    def to_dict(self):
        return {
            "name": self.name,
            "id": self.id,
            "phone": self.phone,
            "email": self.email,
            "employee_type": self.employee_type,
            "start_of_work": self.start_of_work,
            "end_of_work": self.end_of_work,
            "Payslip": self.Payslip
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        emp = cls(
            name=data["name"],
            id=data["id"],
            phone=data["phone"],
            email=data["email"],
            employee_type=data["employee_type"],
            start_of_work=data["start_of_work"],
            end_of_work=data["end_of_work"]
        )
        emp.Payslip = data.get("Payslip", [])
        return emp