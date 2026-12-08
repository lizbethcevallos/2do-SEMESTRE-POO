class CuentaBancaria: 
    def __init__(self, titular, numero, saldo):
        self.titular = titular
        self.numero = numero
        self.saldo = saldo 

    def depositar(self, cantidad):
        if cantidad > 0:
            self.saldo += cantidad
            print("Depósito realizado.")
        else:
            print("La cantidad debe ser mayor que cero.")

    def retirar(self, cantidad):
        if cantidad <= 0:
            print("La cantidad debe ser mayor que cero.")
        elif cantidad > self.saldo:
            print("Saldo insuficiente.")
        else:
            self.saldo -= cantidad
            print("Retiro realizado.")

    def consultar_saldo(self):
        print(f"Saldo actual: ${self.saldo:.2f}")

cuenta1 = CuentaBancaria("Ana", "001",100)
cuenta2 = CuentaBancaria("Luis", "002",250)

cuenta1.depositar(50)
cuenta1.retirar(20)
cuenta1.consultar_saldo()
cuenta2.retirar(300)
cuenta2.consultar_saldo()
