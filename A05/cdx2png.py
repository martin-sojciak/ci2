"""
A05 - Converts .cdxml files to .png images using Open Babel (pybel)
and prints the molecules with the lowest and the highest molecular weight.
"""
import os
import sys
from openbabel import pybel




class Converter:
    
    def __init__(self, filenames):
        self.filenames = filenames
        self.results = []
        
    def convert(self, filename):
        """
        Converts one cdxml file to a PNG,
        and remember the molecule's molecular weight."""
        png_name = os.path.splitext(filename)[0] + ".png"
        m = next(pybel.readfile("cdxml", filename))
        """
        This "hydrogenates" the molecules and depicts them with hydrogens instead of radicals but it only works for in specific cases
        
        VALENCE = {6: 4, 7: 3, 8: 2, 16: 2,           
         17: 1,}
        for atom in m.atoms:
            ob = atom.OBAtom
            valence = VALENCE.get(ob.GetAtomicNum())
            if valence is None or ob.GetFormalCharge() != 0:
                continue   
            missing = valence - ob.GetExplicitValence()
            ob.SetImplicitHCount(max(missing, 0))
            """ 
        m.draw(show=False, filename=png_name)
        self.results.append((m.molwt, filename))
        
        
    def convert_all(self):
        for name in self.filenames:
            self.convert(name)
            
    def min_max(self):
        min_mr, min_name = min(self.results)
        max_mr, max_name = max(self.results)
        print(f"Minimal molecular weight is: {min_mr:.2f} in {min_name}, and the highest is: {max_mr:.2f} in {max_name}")
        
        

if __name__ == "__main__":
    converter= Converter(sys.argv[1:])
    converter.convert_all()
    converter.min_max()
    
