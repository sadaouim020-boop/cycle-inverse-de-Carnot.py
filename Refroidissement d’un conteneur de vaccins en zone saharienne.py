class Refrigerateur Carnot:
  def __init__(self, t_chaude: float, t_froide: float)-> None:
  self._valider_temperatures(t_chaude, t_froide)
  self.t_chaude = float(t_chaude)
  self.t_froide = float(t_froide)
  def _valider_temperatures(t_chaude: float, t_froide: float)-> None:
    if not (t_chaude > t_froide > 0):
      raise ValueError
  def cop(self) -> float:
    return self.t_froide / (self.t_chaude - self.t_froide)
  def travail(self, q_froide: float) -> float:
    if q_froide < 0:
      raise ValueError
    return q_froide / self.cop()
  def chaleur_rejetee(self, q_froide: float) -> float:
    return q_froide + self.travail(q_froide)
    def afficher_bilan(self, q_froide: float) -> None:
      cop_val = self.cop()
      w_val = self.travail(q_froide)
      qc_val = self.chaleur_rejetee(q_froide)
      print(f"Source chaude (T_c))
      print(f"Source froide (T_f))
      print(f"Chaleur extraite (Q_f))
      print(f"COP idéal)
      print(f"Travail consommé (W))
      print(f"Chaleur rejetée (Q_c))


      if __name__ == "__main__":
        systeme = RefrigerateurCarnot(t_chaude=323.0, t_froide=277.0)
        systeme.afficher_bilan(q_froide=4200.0)
