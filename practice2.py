def season(month):
    match month:
        case ("january"|"febraury"|"march"):
            return "its winterseason"
        case ("april"|"may"|"june"):
            return "its summerseason"
        case ("july"|"august"|"september"):
            return "its rainyseason"
        case ("october"|"novembe"|"december"):
            return "its autumseason"
        case _:
            return None
            #we should seperate multiple literals with | operator 
        
print(season("may"))
        