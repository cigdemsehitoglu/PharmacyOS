let
    Source = Csv.Document(File.Contents("E:\Projects\pharmacy-management-system\reports\powerbi\Advanced_Data_Quality\Data\Completeness_Details.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true])
    ,ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {{"total_rows", Int64.Type}, {"missing_rows", Int64.Type}, {"completeness_percent", type number}})
in
    ChangedTypes
