use std::fs::File;
use std::io::{self, BufRead, BufReader};

type FileLines = io::Lines<BufReader<File>>;

pub fn input_to_iter(filename: &str) -> impl Iterator<Item = String> {
    match read_lines(filename) {
        Ok(lines) => lines,
        Err(err) => {
            eprintln!("Could not read from {}: {}", filename, err);
            std::process::exit(1);
        }
    }
    .map(|l| match l {
        Ok(line) => line,
        Err(err) => {
            eprintln!("Could not extract line from input: {}", err);
            std::process::exit(1);
        }
    })
}

pub fn input_to_vec(filename: &str) -> Vec<String> {
    input_to_iter(filename).collect()
}

fn read_lines(filename: &str) -> io::Result<FileLines> {
    let file = File::open(filename)?;
    Ok(BufReader::new(file).lines())
}
