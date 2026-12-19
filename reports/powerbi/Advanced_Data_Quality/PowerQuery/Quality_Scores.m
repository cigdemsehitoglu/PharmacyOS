let
    Source = Csv.Document(File.Contents("E:\Projects\pharmacy-management-system\reports\powerbi\Advanced_Data_Quality\Data\Quality_Scores.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true])
    ,ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {{"score", type number}, {"tested", Int64.Type}, {"exceptions", Int64.Type}})
in
    ChangedTypes
