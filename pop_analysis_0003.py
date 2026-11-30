
t:
        return int(round(self.project(years) * (self.urban_pct / 100.0)))

            def density(self, years: int) -> float:
                        return round(self.project(years) / self.area_km2, 2)

                        def simulate_0003() -> dict:
                                m = PopulationModel('Uganda', 49900000, 241038, 3.19, 26.8)
                                    return {'region': m.region, 'year': 2039, 'pop': m.project(13), 'urban': m.urban_pop(13), 'density': m.density(13), 'meta': asdict(m)}

                                    if __name__ == '__main__':
                                            print(json.dumps(simulate_0003(), indent=2))
                                            