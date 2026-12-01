import station

#Station where the chefs can deliver the finished dishes to complete an order
class DeliveryCounter(station.Station):
    def __init__(self, row, column):
        super().__init__(row, column)