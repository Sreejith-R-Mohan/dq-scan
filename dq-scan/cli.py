# import click
from filereader import FileReader
from dataprofile import DataProfile
# @click.command()
# @click.option("--name", default="World", help="Your name")

# def hello(name):
#     click.echo(f'Hiiii {name}')


# if __name__ == '__main__':
#     hello()


file = './sample.csv'

t= FileReader(file)
df = t.read()

dp = DataProfile(df)

dp.dataset_summary()