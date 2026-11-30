
jection Model: Kenya (2026-2037)
from dataclasses import dataclass, asdict
import math, json

@dataclassclass PopulationModel:
    region: str
        base_pop: int
            area_km2: float    growth_pct: float    urban_pct: float
    dataclass        return int(round(self.base_pop * ((1.0 + self.growth_pct / 100.dataclass
        dataclass        return int(round(self.project(years) * (self.urban_pct / 100.0)))

            def density(self, years: int) -> float:
                        return round(self.project(years) / self.area_km2, 2)

                        def simulate_0013() -> dict:
                                m = PopulationModel('Kenya', 56400000, 580367, 3.02, 29.5)
                                    return {'region': m.region, 'year': 2037, 'pop': m.project(11), 'urban': m.urban_pop(11), 'density': m.density(11), 'meta': asdict(m)}

                                    if __name__ == '__main__':
                                            print(json.dumps(simulate_0013(), indent=2))
                                            