def brew_chai(flavour):

      if flavour not in ["masala","ginger"]:
            raise ValueError("Unsupported flavour...")
      print(f"brewing{flavour} chai...")

brew_chai("mint")