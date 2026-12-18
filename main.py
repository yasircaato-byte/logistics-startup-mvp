# SECTION 1: Truck, Cargo and Trip profit calculation
ceo = 'Yasir .M. Muhammad'
print('CEO & FOUNDER:', ceo)
number_plate = 'ABZ 4822'
truck_capacity_tons = 50
route = 'Lusaka - Ndola'

client = 'Copperbelt cement ltd '
cargo_weight_tons = 40
cargo_route = 'Lusaka - Ndola'
payment_zmw = 18500

fuel_cost_per_km = 34.2
distance_km = 200
total_fuel_cost = round(fuel_cost_per_km * distance_km, 2)

net_profit = round(payment_zmw - total_fuel_cost, 2)

print( 'Truck:',number_plate)
print('Capacity:',truck_capacity_tons)
print('Route:',route)
print('Client:',client)
print('Weight:',cargo_weight_tons)
print('Cargo route:',cargo_route)
print('Payment:',payment_zmw)
print('Fuel cost:',fuel_cost_per_km)
print('Distance:',distance_km)
print('Trip fuel cost:',total_fuel_cost)
print('Trip profit:',net_profit)

# SECTION 2: Automate dispatch and decision making
if route != cargo_route:
    print('DEAL FAILED: Routes dont match')
elif truck_capacity_tons < cargo_weight_tons:
    print('DEAL FAILED: Load too heavy for truck to carry')
elif net_profit < 0:
    print('DEAL FAILED: Trip not profitable')
else:
    print('DEAL PASSED')

# SECTION 3: Fleet list of truck dictionaries
fleet = [
    {'plate': 'ABZ 4822', 'Capacity': 50, 'route': 'Lusaka - Ndola'},
    {'plate': 'BAC 5555', 'Capacity': 20, 'route': 'Lusaka - Livingstone'}
]   
cargo = [
    {'client': 'copperbelt cement ltd', 'weight': '40', 'route': 'Lusaka - Ndola', 'payment': 18500}
]
print('Total truck in fleet:', len(fleet))
print('First truck plate:', fleet[0]['plate'])
print('Second truck plate:', fleet[1]['plate'])




    
