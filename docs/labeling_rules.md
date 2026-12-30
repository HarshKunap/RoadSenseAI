# Labeling Rules

Follow these for every frame, so the model always sees the same answer for the same kind of object.

## Classes

| ID | Class | Includes |
|----|-------|----------|
| 0 | person | Pedestrians and riders |
| 1 | bicycle | Bicycles |
| 2 | car | Cars, SUVs, taxis |
| 3 | motorcycle | Motorcycles and scooters |
| 4 | bus | Buses and minibuses |
| 5 | truck | Trucks and small goods vehicles, such as a Tata Ace |
| 6 | autorickshaw | Autos |

## Decisions

- **Minibus or Traveller is a bus.** A separate class would need many more examples.
- **Small goods vehicle is a truck.** It carries goods, not passengers.
- **Bike with a rider gets two boxes.** One for the motorcycle, one for the person.

## Drawing boxes

- Label every object from these classes that can be recognised, including on the other side of the road.
- Keep the box tight around the part that is visible.
- Do not label the driver or passengers of the car that is recording.
- Do not label people inside other cars, buses or trucks. Label riders on bikes, one box per person.
- If it cannot be recognised even when zoomed in, leave it out.
