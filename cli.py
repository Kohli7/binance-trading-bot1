import typer
from bot.orders import place_order

app = typer.Typer()

@app.command()
def trade(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float
):
    
    result = place_order(
        symbol=symbol.upper(),
        side=side.upper(),
        order_type=order_type.upper(),
        quantity=quantity
    )

    print("Result:", result)


if __name__ == "__main__":
    app()
