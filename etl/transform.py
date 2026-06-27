import pandas as pd

from mapping.column_mapping import COLUMN_MAPPING


class DataTransformer:

    @staticmethod
    def clean_column_names(df):
        """
        Standardize column names and apply column mapping.
        """

        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
            .str.replace("-", "_")
        )

        # Rename columns using mapping
        df.rename(columns=COLUMN_MAPPING, inplace=True)
        print("Columns after rename:")
        print(df.columns.tolist())
        return df

    @staticmethod
    def remove_duplicates(df):

        return df.drop_duplicates()

    @staticmethod
    def remove_empty_rows(df):

        return df.dropna(how="all")

    @staticmethod
    def clean_numeric_columns(df):

        numeric_columns = [
            "twelfth_percentage",
            "tenth_percentage",
            "entrance_cut_off",
            "cgpa",
            "attendance",
            "package_lpa",
            "backlogs",
            "sanctioned_seats",
            "admitted_seats"
        ]

        for col in numeric_columns:

            if col in df.columns:

                # Remove % if present
                df[col] = (
                    df[col]
                    .astype(str)
                    .str.replace("%", "", regex=False)
                    .str.strip()
                )

                df[col] = pd.to_numeric(
                    df[col],
                    errors="coerce"
                )
        #print(df[["twelfth_percentage"]].head())
        #print(df["twelfth_percentage"].dtype)
        return df
        
    @staticmethod
    def replace_numeric_nulls(df):

        numeric_cols = df.select_dtypes(include="number").columns
    
        df[numeric_cols] = df[numeric_cols].fillna(0)

        return df
    
    @staticmethod
    def clean_dataframe(df):

        df = DataTransformer.clean_column_names(df)

        df = DataTransformer.remove_duplicates(df)

        df = DataTransformer.remove_empty_rows(df)

        df = DataTransformer.clean_numeric_columns(df)

        df = DataTransformer.replace_numeric_nulls(df)
        
        return df