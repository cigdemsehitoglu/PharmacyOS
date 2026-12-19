let
    Source = Csv.Document(File.Contents("E:\Projects\pharmacy-management-system\reports\powerbi\Advanced_Data_Quality\Data\Consistency_Details.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true])
in
    PromotedHeaders
