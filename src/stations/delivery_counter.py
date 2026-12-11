from stations.station import Station
from match.service_board import ServiceBoard

#Delivery station where chefs serve plated dishes to complete active orders
class DeliveryCounter(Station):
    def __init__(self, row: int, column: int, service_board: ServiceBoard):
        super().__init__(row, column)
        if not isinstance(service_board, ServiceBoard):
            raise TypeError("service_board must be a ServiceBoard instance.")
        self.__service_board = service_board

    @property
    def service_board(self):
        return self.__service_board

    #Submits the chef's held dish to the service board and clears their hands if accepted
    def interact(self, chef):
        if self.__service_board.deliver_dish(chef.held_dish):
            chef.held_dish = None