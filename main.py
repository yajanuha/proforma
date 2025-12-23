import pandas as pd
import numpy as np
import os


def leer_excel_inteligente(ruta_archivo):
    print(" leyendo el archivo desde:")
    print(os.path.abspath(ruta_archivo))

    if not os.path.exists(ruta_archivo):
        print(f" Error: El archivo '{ruta_archivo}' no existe en la carpeta.")
        return

    try:
       
        df = pd.read_excel(ruta_archivo)

        for i in range(len(df)):
            if 'ITEM NO.' in df.iloc[i].astype(str).values:
                df.columns = df.iloc[i]
                df = df.iloc[i + 1:].reset_index(drop=True)
                break

   
        df = df.dropna(how="all").reset_index(drop=True)

      
        df.columns = df.columns.astype(str)

        
        campos_a_buscar = [
            'ITEM NO.',
            'DESCRIPTION',
            'TOTAL AMOUNT',
            'QUANTTIY\n(UNIT)',
            'FOB QINGDAO UNIT PRICE PER UNIT'
        ]

        datos_en_arrays = {}

        print("\n--- PROCESANDO CAMPOS ---")

        for campo in campos_a_buscar:

            if campo == 'FOB QINGDAO UNIT PRICE PER UNIT':
                columna_encontrada = [
                    c for c in df.columns
                    if 'FOB' in str(c).upper() and 'QINGDAO' in str(c).upper()
                ]
            else:
                columna_encontrada = [
                    c for c in df.columns
                    if campo.replace("\n", "").strip()
                    in str(c).replace("\n", "").strip()
                ]

            if columna_encontrada:
                nombre_real = columna_encontrada[0]

                if campo == 'FOB QINGDAO UNIT PRICE PER UNIT':
                    datos_en_arrays[campo] = (
                        df.loc[
                            pd.to_numeric(
                                df['QUANTTIY\n(UNIT)'],
                                errors='coerce'
                            ) == 1,
                            'TOTAL AMOUNT'
                        ]
                        .to_numpy()
                    )
                else:
                    datos_en_arrays[campo] = (
                        df[nombre_real]
                        .fillna("Vacío")
                        .to_numpy()
                    )

                print(f"✅ Campo '{campo}' leído correctamente.")
            else:
                datos_en_arrays[campo] = np.array(["CAMPO NO ENCONTRADO"])
                print(f"Campo '{campo}' NO encontrado.")

        
        print("\n" + "=" * 40)
        print("RESULTADOS DE LOS ARRAYS")
        print("=" * 40)

        for campo, array in datos_en_arrays.items():
            print(f"\n🔹 ARRAY [{campo}]:")
            print(array)

     
        print("\n TOTAL AMOUNT (solo números):")
        total_amount_limpio = pd.to_numeric(
            datos_en_arrays['TOTAL AMOUNT'],
            errors='coerce'
        )
        print(total_amount_limpio)

    except Exception as e:
        print(f" Error inesperado al procesar el archivo: {e}")


leer_excel_inteligente(r"C:\Users\USER\Downloads\proforma.xlsx")
