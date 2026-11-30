
rt math, json

@dataclass
class PopulationModel:
        region: str
            base_pop: in    area_km2: float    growth_pct: float    urban_pct: float

                def project(self, years: int) -> in        return int(round(self.base_pop * ((1.0 + self.growth_pct / 100.0) ** years)))

                 def urban_pop(self, years: int) -> int        return int(round(self.project(years) * (self.urban_pct / 100.0)))

                     def density(self, years: int) -> float:
                                return round(self.project(years) / self.area_km2, 2)

                                def simulate_0027() -> dict:
                                        m = PopulationModel('Uganda', 49900000, 241038, 2.44, 26.8)
                                            return {'r8egion': m.region, 'year': 2039, 'pop': m.project(13), 'urban': m.urban_pop(13), 'density': m.density(13), 'meta': asdict(m)}

                                            if __name__ == '__main__':
                                                    print(json.dumps(simulate_0027(), indent=2))
                                                    